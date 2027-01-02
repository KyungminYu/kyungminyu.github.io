---
title: "MoCo"
permalink: /notes/machine-learning/ssl/moco/
source_note: "Machine Learning/SSL/MoCo.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# MoCo (Momentum Contrast)

## MoCo 개요

MoCo(Momentum Contrast)는 Contrastive Learning 기반의 SSL 방법론이다.

- **No Decoder**: Auto Encoder 계열처럼 디코더를 두지 않는다.
- **No Proxy Task**: Rotation/Jigsaw 같은 휴리스틱 태스크를 쓰지 않는다.
- 대신 **Contrastive Loss** 를 이용해 positive / negative 샘플의 관계만으로 학습한다.

### SimCLR의 한계

> **Negative Sample을 어떻게 다루느냐** 가 Contrastive Learning의 핵심 문제이다.

- SimCLR은 InfoNCE를 이용하여 loss를 계산하며, **미니배치** 로 negative sample을 다룬다.
- 성능을 높이려면 배치를 키워야 하지만, 이미지를 배치 상태로 다루면 **막대한 GPU 메모리** 가 필요하다.
- 일반적인 GPU 환경에서는 학습이 사실상 불가능하다.

### MoCo의 해결책

> **Momentum Contrast for Unsupervised Visual Representation Learning**

- **Queue** 를 이용하여 임베딩 형태로 negative sample을 저장 → 메모리 효율적으로 대규모 dictionary 구성
- **Momentum Encoder** 를 이용하여 학습에 regularization을 가함 → dictionary의 일관성 유지

---

## Method

### 1) Contrastive Learning (InfoNCE Loss)

- SimCLR과 동일한 InfoNCE Loss 구조를 사용한다.
- 차이점: Negative sample을 미니배치가 아닌 **큐(Queue)에서 가져온다**.
- 큐에는 이전 step에서 미리 계산된 임베딩이 저장되어 있다.

### 2) Dictionary (Momentum Encoder & Update)

MoCo는 학습을 **사전(dictionary) 조회** 문제로 바라본다.

#### A. Large Dictionary

> 큰 사전은 **노이즈를 감소** 시킨다.

- 이미지 원본 대신 **임베딩 벡터** 로 저장하므로, 적은 메모리로 대량의 데이터를 다룰 수 있다.
- 배치 크기와 무관하게 dictionary 크기를 키울 수 있다 (기본값 K=65536).

#### B. Consistent Dictionary

> Query와 Queue를 비교할 때 **일관성(consistency)** 을 유지해야 한다.

- 인코더가 매 step마다 크게 바뀌면, 큐에 저장된 과거 임베딩과 현재 임베딩 사이에 불일치가 생긴다.
- 이를 해결하기 위해 **Momentum Encoder** 를 사용한다.

- Key Encoder의 파라미터는 Query Encoder의 파라미터를 **지수이동평균(EMA)** 으로 천천히 따라간다.
- $\theta_k \leftarrow m \cdot \theta_k + (1 - m) \cdot \theta_q$ , 보통 $m = 0.999$

### 3) Shuffling Batch Norm

> Batch Normalization을 통한 **정보 누출** 로 모델 성능이 하락하는 문제를 해결한다.

- 일반적으로 각 GPU에 배치를 할당하면, 배치 자체의 distribution 차이로 인해 임베딩 결과에 차이가 발생한다.
- 모델이 이 통계적 차이를 shortcut으로 이용하여 학습 성능이 저하될 수 있다.
- **해결**: Key Encoder(Momentum Encoder)에 입력할 데이터를 **전체 GPU에 걸쳐 셔플** 한다.
- Shuffled batch는 전체 데이터를 통틀어서 가져오므로, BN 통계에 노이즈를 주어 shortcut 학습을 방지한다.

### InfoNCE 수식 및 구조 비교 (이미지 요약)
- **InfoNCE Loss**:
  $$\mathcal{L}_q = -\log \frac{\exp(q \cdot k_+ / \tau)}{\sum_{i=0}^{K} \exp(q \cdot k_i / \tau)}$$
- **End-to-end vs Memory Bank vs MoCo**:
  - `(a) End-to-end (SimCLR)`: $x^q, x^k$ 모두 각각 encoder $q$, encoder $k$를 거쳐 양방향 gradient가 흐른다.
  - `(b) Memory Bank`: $x^q$만 encoder와 gradient를 거치고, $k$는 memory bank에서 sampling한다(gradient 없음, 일관성 저하).
  - `(c) MoCo`: $x^q$는 encoder(gradient 흐름), $x^k$는 **momentum encoder**(gradient 없음, $\theta_k \leftarrow m\theta_k + (1-m)\theta_q$)를 거쳐 `queue`에 concat한다.

---

## Conceptual Comparison

세 가지 Contrastive Learning 접근법의 구조적 차이를 비교한다.

### End-to-End (SimCLR 방식)

- 두 개의 인코더를 사용하며, **양방향 [역전파](/notes/machine-learning/core-concepts/backpropagation/)** 가 가능하다.
- Dictionary 크기 = 배치 크기 → **GPU 메모리 사용량이 크다**.
- 결과: 성능은 좋지만 비용이 매우 높다.

### Memory Bank

- Memory Bank에 모든 샘플의 키를 저장하여 dictionary를 구성한다.
- Dictionary 크기에 대한 비용이 적게 든다.
- **단방향 [역전파](/notes/machine-learning/core-concepts/backpropagation/)** — Memory Bank의 키는 gradient가 흐르지 않는다.
- **문제**: 인코더가 계속 업데이트되므로, 과거에 저장된 키와 현재 키 사이에 **일관성(consistency)이 떨어진다**.
- 결과: 연산은 줄지만 성능이 감소한다.

### MoCo

- Memory Bank와 동일한 구조이나, 키를 **Momentum Encoder** 에서 추출한다.
- Momentum Encoder는 천천히 업데이트되므로, **일관성 있는(consistent) dictionary** 를 얻을 수 있다.
- 동일하게 **단방향 [역전파](/notes/machine-learning/core-concepts/backpropagation/)** 를 사용한다.
- 결과: **가장 좋은 성능**

> MoCo는 큰 dictionary를 저비용으로 유지하면서, Momentum Encoder를 통해 일관성 있는 키를 제공함으로써 성능을 높였다.

---

## Experiments

### [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/): Momentum

- Query Encoder와 Key Encoder가 같은 가중치를 공유할 때 ($m = 0$) 성능이 가장 낮다.
- Momentum $m$ 이 클수록 (weight가 천천히 변할수록) 성능이 상승한다.
- $m = 0.999$ 에서 최적 성능을 달성한다.

### Linear Evaluation

- MoCo로 사전학습한 backbone에 linear classifier를 붙여 평가한다.
- Supervised learning과 비교 가능한 성능을 보인다.

### Localization Experiments

- Object detection, segmentation 등 downstream task에서도 MoCo 사전학습이 효과적이다.

---

## Conclusion

- **Dictionary 기반 Contrastive Learning** 프레임워크를 제안하였다.
- **Large Dictionary**: 임베딩을 Queue(Memory Bank)에 저장하여, 배치 크기와 무관하게 대규모 negative sample을 활용한다.
- **Consistent Dictionary**: Momentum Encoder를 이용하여, 큐에 저장된 키의 일관성을 보장한다.
- 좋은 성능과 효율적인 비용 관리를 동시에 달성하였다.

---

# 구현 코드 설명 (`code/train_moco.py`)

## Method Code 설명

`MoCo.forward(im_q, im_k)` 내부 동작을 단계별로 살펴본다.
여기서 `im_q`, `im_k` 는 하나의 원본 이미지에 서로 다른 augmentation을 적용한 두 view이다.

### 1) Query 임베딩 추출

- Query Encoder(ResNet-50 + MLP)를 통해 query 이미지를 임베딩 `q` 로 매핑한다.
- L2 정규화를 적용하여 코사인 유사도 계산이 가능하도록 한다.

```python
q = self.encoder_q(im_q)        # queries: NxC
q = nn.functional.normalize(q, dim=1)
```

### 2) Key 임베딩 추출 (no gradient)

- Key Encoder는 **gradient를 받지 않는다** — `torch.no_grad()` 블록 안에서 실행된다.
- 먼저 **Momentum Update** 로 Key Encoder의 파라미터를 갱신한다.
- 그 후 **Batch Shuffle** → Key Encoder 통과 → **Batch Unshuffle** 순서로 키를 추출한다.

```python
with torch.no_grad():
    self._momentum_update_key_encoder()

    im_k, idx_unshuffle = self._batch_shuffle_ddp(im_k)
    k = self.encoder_k(im_k)
    k = nn.functional.normalize(k, dim=1)
    k = self._batch_unshuffle_ddp(k, idx_unshuffle)
```

> SimCLR과의 핵심 차이: SimCLR은 **동일한 인코더** 로 두 view를 모두 처리하지만, MoCo는 **Query Encoder와 Key Encoder를 분리** 하여 Key 쪽은 gradient 없이 Momentum으로만 업데이트한다.

### 3) Momentum Update

- Key Encoder의 파라미터를 Query Encoder의 파라미터를 이용해 **지수이동평균(EMA)** 으로 천천히 갱신한다.
- $m = 0.999$ 로, Key Encoder는 매우 느리게 변한다 → dictionary 일관성 유지

```python
@torch.no_grad()
def _momentum_update_key_encoder(self):
    for param_q, param_k in zip(self.encoder_q.parameters(), self.encoder_k.parameters()):
        param_k.data = param_k.data * self.m + param_q.data * (1. - self.m)
```

### 4) Logit 계산

- **Positive logit**: query `q` 와 같은 이미지에서 나온 key `k` 의 내적 → `Nx1`
- **Negative logit**: query `q` 와 큐에 저장된 모든 키의 내적 → `NxK`
- 둘을 concat하여 `Nx(1+K)` 크기의 logit 행렬을 만든다.

```python
l_pos = torch.einsum('nc,nc->n', [q, k]).unsqueeze(-1)   # Nx1
l_neg = torch.einsum('nc,ck->nk', [q, self.queue.clone().detach()])  # NxK
logits = torch.cat([l_pos, l_neg], dim=1)   # Nx(1+K)
logits /= self.T  # temperature scaling
```

> SimCLR과의 차이: SimCLR은 `2N x 2N` 유사도 행렬을 만들지만, MoCo는 **positive 1개 + queue의 K개 negative** 로 구성된다. Queue 덕분에 배치 크기와 무관하게 대규모 negative sample을 활용할 수 있다.

### 5) Label 생성 & Loss 계산

- Logit의 **0번째 열** 이 항상 positive pair이므로, label은 모두 `0` 이다.
- `cross_entropy(logits, labels)` → InfoNCE Loss와 동일한 형태

```python
labels = torch.zeros(logits.shape[0], dtype=torch.long).cuda()
loss = F.cross_entropy(logits, labels, reduction='mean')
```

### 6) Dequeue & Enqueue

- 현재 step에서 계산된 key `k` 를 큐에 **enqueue** 한다.
- 큐가 가득 차면 가장 오래된 키를 **dequeue** 한다 (FIFO 방식).
- `all_gather` 로 모든 GPU의 키를 모은 후 큐에 삽입한다.

```python
@torch.no_grad()
def _dequeue_and_enqueue(self, keys):
    keys = concat_all_gather(keys)
    batch_size = keys.shape[0]
    ptr = int(self.queue_ptr)
    self.queue[:, ptr:ptr + batch_size] = keys.T
    ptr = (ptr + batch_size) % self.K
    self.queue_ptr[0] = ptr
```

---

## Batch Shuffle / Unshuffle (Shuffling BN 구현)

CH01-06에서 설명한 Shuffling Batch Norm의 실제 구현이다.

### Shuffle

1. `concat_all_gather` 로 모든 GPU의 입력을 모은다.
2. **랜덤 셔플 인덱스** 를 생성하고, 모든 GPU에 broadcast한다.
3. 셔플된 인덱스에서 자기 GPU에 해당하는 부분만 취해 Key Encoder에 입력한다.
4. 복원용 인덱스 `idx_unshuffle` 을 함께 반환한다.

### Unshuffle

- Key Encoder 통과 후, 저장해둔 `idx_unshuffle` 을 이용해 **원래 순서로 복원** 한다.
- 이를 통해 query와 key의 대응 관계가 올바르게 유지된다.

> 핵심: 셔플은 **BN 통계를 교란** 시켜 shortcut 학습을 방지하고, 언셔플로 **pair 대응은 유지** 한다.

---

## SimCLR vs MoCo 코드 구조 비교

| 항목 | SimCLR | MoCo |
|---|---|---|
| 인코더 | 1개 (공유) | 2개 (Query + Key) |
| Key Encoder 업데이트 | 역전파 (gradient) | Momentum (EMA, no gradient) |
| Negative sample 출처 | 미니배치 내 다른 샘플 | Queue (K=65536) |
| Logit 행렬 크기 | `2N x 2N` | `N x (1+K)` |
| Label 구조 | positive 인덱스가 행마다 다름 | 항상 0번째 열 |
| 배치 크기 의존성 | 배치가 클수록 성능 향상 | 배치 크기와 무관 |
| BN 처리 | SyncBatchNorm | Shuffling BN |

---

## 학습 파이프라인

### 하이퍼파라미터

```python
dim = 128      # feature dimension
K = 65536      # queue size (negative key 수)
m = 0.999      # momentum coefficient
T = 0.07       # temperature
lr = 0.1       # learning rate
batch_size = 256
epochs = 100
optimizer = SGD(momentum=0.9, weight_decay=5e-4)
```

### Data Augmentation

- `RandomResizedCrop(224)` — scale (0.2, 1.0)
- `ToTensor` + ImageNet Normalize

> 코드에서는 ColorJitter, Grayscale, GaussianBlur, HorizontalFlip이 주석 처리되어 있다. 실험 목적에 따라 augmentation 조합을 조절할 수 있다.

### 학습 루프

1. 에포크마다 `DistributedSampler.set_epoch(epoch)` 로 셔플링 갱신
2. `adjust_learning_rate` 로 코사인 스케줄 적용
3. `train_epoch` 에서 forward → loss → [backward](/notes/machine-learning/core-concepts/backpropagation/) → step 반복
4. Rank 0 프로세스에서 체크포인트 저장
5. 최종적으로 **Query Encoder의 backbone 가중치** 만 저장 (`resnet50.pth`) → downstream task에 사용

---

## 실제 코드

```python
class MoCo(nn.Module):
    def __init__(self, dim=128, K=65536, m=0.999, T=0.07, mlp=True):
        super(MoCo, self).__init__()
        self.K = K
        self.m = m
        self.T = T

        # Query Encoder, Key Encoder 생성
        self.encoder_q = torchvision.models.resnet50(num_classes=dim, zero_init_residual=True)
        self.encoder_k = torchvision.models.resnet50(num_classes=dim, zero_init_residual=True)

        if mlp:  # Projection Head: Linear -> ReLU -> Linear
            dim_mlp = self.encoder_q.fc.weight.shape[1]
            self.encoder_q.fc = nn.Sequential(nn.Linear(dim_mlp, dim_mlp), nn.ReLU(), self.encoder_q.fc)
            self.encoder_k.fc = nn.Sequential(nn.Linear(dim_mlp, dim_mlp), nn.ReLU(), self.encoder_k.fc)

        # Key Encoder 초기화: Query Encoder와 동일한 가중치, gradient 비활성화
        for param_q, param_k in zip(self.encoder_q.parameters(), self.encoder_k.parameters()):
            param_k.data.copy_(param_q.data)
            param_k.requires_grad = False

        # Queue 초기화: dim x K 크기의 랜덤 벡터 (L2 정규화)
        self.register_buffer("queue", torch.randn(dim, K))
        self.queue = nn.functional.normalize(self.queue, dim=0)
        self.register_buffer("queue_ptr", torch.zeros(1, dtype=torch.long))

    def forward(self, im_q, im_k):
        # 1. Query 임베딩
        q = self.encoder_q(im_q)
        q = nn.functional.normalize(q, dim=1)

        with torch.no_grad():
            # 2. Momentum Update
            self._momentum_update_key_encoder()
            # 3. Batch Shuffle → Key 임베딩 → Batch Unshuffle
            im_k, idx_unshuffle = self._batch_shuffle_ddp(im_k)
            k = self.encoder_k(im_k)
            k = nn.functional.normalize(k, dim=1)
            k = self._batch_unshuffle_ddp(k, idx_unshuffle)

        # 4. Logit 계산 (positive + negative)
        l_pos = torch.einsum('nc,nc->n', [q, k]).unsqueeze(-1)
        l_neg = torch.einsum('nc,ck->nk', [q, self.queue.clone().detach()])
        logits = torch.cat([l_pos, l_neg], dim=1)
        logits /= self.T

        # 5. Label & Loss
        labels = torch.zeros(logits.shape[0], dtype=torch.long).cuda()
        self._dequeue_and_enqueue(k)
        loss = F.cross_entropy(logits, labels, reduction='mean')
        return loss
```

---

## 관련 개념
- [SSL Overview](/notes/machine-learning/ssl/ssl-overview/)
- [SimCLR](/notes/machine-learning/ssl/simclr/)
- [BYOL](/notes/machine-learning/ssl/byol/)
