---
title: "BYOL"
permalink: /notes/machine-learning/ssl/byol/
source_note: "Machine Learning/SSL/BYOL.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# BYOL (Bootstrap Your Own Latent)

## BYOL 개요

BYOL(Bootstrap Your Own Latent)은 **negative sample을 명시적으로 사용하지 않고** representation을 학습하는 SSL 방법론이다.

- 하나의 이미지에서 서로 다른 augmentation을 적용한 두 view를 만든다.
- 한 view의 online network 출력이 다른 view의 target network 출력을 예측하도록 학습한다.
- InfoNCE처럼 negative sample을 밀어내는 loss를 쓰지 않는다.
- 대신 **online/target network 비대칭 구조**, **predictor**, **stop-gradient**, **momentum update(EMA)** 를 이용해 collapse를 방지한다.

### 기존 Contrastive Learning의 한계

SimCLR, MoCo 계열은 좋은 성능을 보였지만, negative sample을 어떻게 구성하느냐에 민감했다.

- InfoNCE는 negative sample 수가 충분히 많을수록 안정적으로 동작한다.
- 같은 semantic class에 속하는 이미지도 negative로 취급되어 서로 밀려날 수 있다. 이를 **false negative** 문제라고 한다.
- 배치 크기, queue 크기, augmentation 조합에 따라 성능 차이가 크게 난다.
- 큰 배치나 큰 dictionary를 유지하기 위한 메모리/구현 비용이 크다.

> BYOL의 질문: **Negative sample 없이 positive pair만으로도 좋은 representation을 학습할 수 있을까?**

---

## Collapsing Problem

Positive pair만 가깝게 만드는 목적함수를 그대로 쓰면 **collapsing problem** 이 발생할 수 있다.

- 모든 입력 이미지를 같은 상수 벡터로 매핑하면, positive pair 사이의 거리는 항상 0이 된다.
- loss는 낮아지지만, 이미지의 semantic 정보를 담은 representation은 학습되지 않는다.
- 따라서 positive-only SSL에서는 collapse를 막는 구조적 장치가 필요하다.

> 핵심은 "같은 라벨의 이미지를 같은 출력으로 만드는 문제"가 아니라, **모든 입력이 구분 불가능한 하나의 표현으로 무너지는 문제** 이다.

---

## Method

### 1) Online Network & Target Network

BYOL은 두 개의 네트워크를 사용한다.

| 구성 | 역할 | 업데이트 방식 |
|---|---|---|
| **Online Network** | 현재 학습되는 네트워크 | loss를 통해 gradient update |
| **Target Network** | online network가 예측해야 할 bootstrap target 제공 | gradient 없이 EMA로 update |

하나의 이미지 $x$ 에 두 augmentation $t_1$, $t_2$ 를 적용한다.

$$
v_1 = t_1(x), \quad v_2 = t_2(x)
$$

Online network는 encoder, projector, predictor로 구성된다.

$$
p_\theta(v) = q_\theta(g_\theta(f_\theta(v)))
$$

Target network는 encoder와 projector만 사용한다.

$$
z_\xi(v) = g_\xi(f_\xi(v))
$$

### 2) Loss: Normalized L2 Loss

BYOL은 InfoNCE를 쓰지 않는다. Negative sample과의 관계를 계산하지 않고, online prediction과 target projection을 직접 맞춘다.

정규화된 벡터에 대해 L2 loss를 쓰며, 이는 negative cosine similarity와 같은 형태이다.

$$
\mathcal{L}_{1 \rightarrow 2}
= \left\| \bar{p}_\theta(v_1) - \operatorname{sg}(\bar{z}_\xi(v_2)) \right\|_2^2
= 2 - 2 \cdot \frac{\langle p_\theta(v_1), z_\xi(v_2) \rangle}{\|p_\theta(v_1)\|_2 \|z_\xi(v_2)\|_2}
$$

여기서 $\operatorname{sg}$ 는 stop-gradient를 의미한다.

### 3) [Symmetric Loss](/notes/machine-learning/core-concepts/symmetric-loss/)

한 방향만 학습하지 않고, 두 view의 방향을 바꾸어 한 번 더 계산한다.

$$
\mathcal{L}
= \mathcal{L}_{1 \rightarrow 2}
+ \mathcal{L}_{2 \rightarrow 1}
$$

### 4) Momentum Update & Stop Gradient

Target network는 gradient로 학습하지 않는다. Online network가 gradient로 업데이트된 뒤, target network가 online network를 천천히 따라가도록 EMA로 갱신한다.

$$
\xi \leftarrow \tau \xi + (1 - \tau)\theta
$$

- $\theta$: online network 파라미터
- $\xi$: target network 파라미터
- $\tau$: momentum coefficient

> MoCo의 momentum encoder와 유사하지만 목적이 다르다. MoCo는 queue에 저장된 key의 일관성을 유지하기 위해 momentum encoder를 쓰고, BYOL은 negative pair 없이 안정적인 bootstrap target을 만들기 위해 target network를 EMA로 갱신한다.

### 5) Predictor의 역할

Predictor는 online network에만 존재한다.

- Online branch: encoder → projector → **predictor**
- Target branch: encoder → projector

이 비대칭 구조가 BYOL의 중요한 장치이다. Predictor, stop-gradient, target EMA가 함께 작동하면서 단순한 상수 표현으로 collapse되는 것을 방지한다.

---

## SimCLR / MoCo / BYOL 비교

| 항목 | SimCLR | MoCo | BYOL |
|---|---|---|---|
| Loss | InfoNCE | InfoNCE | Normalized L2 / negative cosine |
| Negative sample | 미니배치 내부 | Queue | 명시적으로 사용하지 않음 |
| 네트워크 구조 | 공유 encoder | Query / Key encoder | Online / Target network |
| 보조 구조 | Projection head | Queue, Momentum encoder | Predictor, stop-gradient, EMA target |
| 배치 크기 의존성 | 큼 | 비교적 작음 | 비교적 작음 |
| Collapse 방지 | Negative pair | Negative pair + queue | 비대칭 구조 + EMA target |

---

## 정리

- BYOL은 positive pair만 이용해 학습하면서도 높은 성능을 보인 대표적인 non-contrastive SSL 방법이다.
- 핵심은 online network가 target network의 representation을 예측하는 **self-distillation / bootstrap** 구조이다.
- Target network는 gradient를 받지 않고, online network의 EMA로 천천히 갱신된다.
- Negative sample을 쓰지 않기 때문에 batch size에 덜 민감하지만, 좋은 augmentation은 여전히 중요하다.

---

## BYOL 구현 흐름

BYOL의 전체 학습 파이프라인은 SimCLR, MoCo와 유사하다.

1. 하나의 이미지에서 두 개의 augmented view를 만든다.
2. 두 view를 각각 online / target branch에 넣는다.
3. Online prediction이 target projection을 예측하도록 loss를 계산한다.
4. Online network는 gradient로 업데이트한다.
5. Target network는 gradient 없이 online network의 EMA로 업데이트한다.

### SimCLR과 같은 점

- 강한 image augmentation을 사용한다.
- 하나의 이미지에서 두 view를 만들어 positive pair로 사용한다.
- Downstream task에서는 pre-trained backbone을 활용한다.

### SimCLR과 다른 점

- InfoNCE loss를 쓰지 않는다.
- Negative sample을 명시적으로 사용하지 않는다.
- Online network와 target network를 분리한다.
- Target branch에는 stop-gradient를 적용한다.
- Online branch에만 predictor를 둔다.

---

## Evaluation Protocol

BYOL 논문은 주로 아래 네 가지 실험으로 성능을 평가한다.

| 평가 방식 | 설명 |
|---|---|
| **Linear Evaluation** | SSL로 pre-train한 backbone을 freeze하고, 위에 linear classifier만 학습 |
| **Semi-Supervised Learning** | ImageNet label의 일부(예: 1%, 10%)만 사용하여 fine-tuning |
| **Transfer Learning** | ImageNet pre-training 후 다른 downstream dataset/task에 전이 |
| **Robustness** | batch size, augmentation 조합 변화에 대한 민감도 평가 |

---

## Experiment Results

### 1) Linear Evaluation

- ImageNet linear evaluation에서 BYOL은 당시 강력한 SSL 성능을 보였다.
- Negative sample을 사용하지 않아도 SimCLR, MoCo 계열과 경쟁 가능한 representation을 학습할 수 있음을 보여주었다.

### 2) Semi-Supervised Learning

- Label이 적은 상황에서도 좋은 성능을 보였다.
- 이는 BYOL pre-training이 class label 없이도 downstream classification에 유용한 feature를 학습했음을 의미한다.

### 3) Transfer Learning

- ImageNet에서 학습한 backbone을 다른 데이터셋과 task로 옮겼을 때도 좋은 성능을 보였다.
- 즉, BYOL이 단순히 ImageNet linear evaluation에만 맞는 representation을 학습한 것이 아니라, 일반화 가능한 feature를 학습했다는 근거가 된다.

### 4) Robustness to Batch Size & Augmentation

- Contrastive learning은 batch 안의 negative sample 수가 중요하므로 batch size가 줄어들면 성능이 크게 떨어질 수 있다.
- BYOL은 negative sample을 사용하지 않기 때문에 batch size 감소에 비교적 강하다.
- 다만 augmentation이 불필요한 것은 아니다. BYOL도 서로 다른 view를 만들기 위한 augmentation 품질에 영향을 받는다.
- 정리하면 BYOL은 SimCLR보다 batch size와 augmentation setting에 덜 민감하지만, augmentation 자체는 여전히 핵심 요소이다.

---

## Collapse를 피하는 이유

BYOL이 collapse를 피하는 원인은 하나의 요소만으로 설명하기 어렵다. 실험적으로 중요한 구성은 다음과 같다.

- **Stop-gradient**: target branch로 gradient가 흐르지 않게 하여 두 branch가 동시에 같은 방향으로 무너지는 것을 막는다.
- **Momentum target network**: target representation을 천천히 변화시켜 안정적인 예측 대상을 제공한다.
- **Predictor**: online branch에만 predictor를 두어 online/target 구조에 비대칭성을 만든다.
- **Data augmentation**: 같은 semantic을 유지하는 다양한 view를 만들어 representation 학습 신호를 제공한다.

---

## Conclusion

- BYOL은 negative pair 없이 positive pair만으로 representation을 학습할 수 있음을 보인 대표적인 SSL 방법이다.
- InfoNCE 대신 normalized L2 loss를 사용한다.
- Momentum target network와 predictor를 활용한 self-distillation 구조로 collapsing problem을 완화한다.
- Batch size에 덜 민감하고, 다양한 downstream task에서 좋은 성능을 보인다.

### 아키텍처 및 학습 세부 설정 (이미지 요약)
- **아키텍처 흐름**: 입력 $x$에 두 변환 $t, t'$를 적용해 $v, v'$를 생성 → Online branch: $f_\theta \rightarrow y_\theta \rightarrow g_\theta \rightarrow z_\theta \rightarrow q_\theta(z_\theta)$ / Target branch: $f_\xi \rightarrow y'_\xi \rightarrow g_\xi \rightarrow \operatorname{sg}(z'_\xi)$. 학습 종료 후 $f_\theta$만 남기고 $y_\theta$를 representation으로 사용한다.
- **세부 레이어 구성**:
  - **Encoder**: ResNet-50 (`GAP: 2048`, `zero_init_residual=True`)
  - **Projector**: `FC: 4096 → BN → ReLU → FC: 256`
  - **Predictor** (Online 전용): `FC: 256` (코드에서는 hidden→output MLP)
- **Optimization**: LARS optimizer, cosine decay LR schedule, `1000 epochs`, `LR = 0.2 × Batch_Size / 256`, $\tau = 0.996 \sim 1$, `Batch Size = 4096`.

---

# 구현 코드 설명 (`code/train_byol.py`)

## Method Code 설명

`BYOL.forward(image_one, image_two)` 내부 동작을 단계별로 살펴본다.
여기서 `image_one`, `image_two` 는 하나의 원본 이미지에 서로 다른 augmentation을 적용한 두 view이다.

---

## 모델 구성

### 1) Online Encoder / Target Encoder

코드에서는 ResNet-50의 마지막 `fc` layer를 projection head로 교체한다.

```python
self.online_encoder = torchvision.models.resnet50(zero_init_residual=True)
self.online_encoder.fc = nn.Sequential(
    nn.Linear(2048, projection_hidden_size),
    nn.BatchNorm1d(projection_hidden_size),
    nn.ReLU(inplace=True),
    nn.Linear(projection_hidden_size, projection_size)
)

self.target_encoder = torchvision.models.resnet50(zero_init_residual=True)
self.target_encoder.fc = nn.Sequential(
    nn.Linear(2048, projection_hidden_size),
    nn.BatchNorm1d(projection_hidden_size),
    nn.ReLU(inplace=True),
    nn.Linear(projection_hidden_size, projection_size)
)
set_requires_grad(self.target_encoder, False)
```

- `online_encoder`: gradient를 통해 직접 학습되는 branch
- `target_encoder`: gradient를 받지 않고 EMA로만 업데이트되는 branch
- 현재 코드에서는 encoder와 projector가 `ResNet.fc` 안에 함께 묶여 있다.

> 원래 BYOL 구조에서는 target encoder를 online encoder와 같은 가중치로 초기화한 뒤, 이후부터 EMA로 갱신한다.

### 2) Online Predictor

Predictor는 online branch에만 존재한다.

```python
self.online_predictor = nn.Sequential(
    nn.Linear(projection_size, projection_hidden_size),
    nn.BatchNorm1d(projection_hidden_size),
    nn.ReLU(inplace=True),
    nn.Linear(projection_hidden_size, projection_size)
)
```

Target branch에는 predictor가 없다. 이 비대칭 구조가 collapse를 막는 데 중요한 역할을 한다.

---

## Forward 흐름

### 1) Online prediction 계산

두 augmented view를 online encoder와 predictor에 통과시킨다.

```python
online_pred_one = self.online_predictor(self.online_encoder(image_one))
online_pred_two = self.online_predictor(self.online_encoder(image_two))
```

- `online_encoder(image_one)`: 첫 번째 view의 projection
- `online_predictor(...)`: target projection을 예측하기 위한 prediction

### 2) Target projection 계산

Target branch는 gradient를 받지 않는다.

```python
with torch.no_grad():
    target_proj_one = self.target_encoder(image_one)
    target_proj_two = self.target_encoder(image_two)
```

- `torch.no_grad()` 로 target branch의 gradient 계산을 막는다.
- loss 계산 시에도 `.detach()` 를 사용하여 target projection을 고정된 값으로 취급한다.

### 3) [Symmetric loss](/notes/machine-learning/core-concepts/symmetric-loss/) 계산

BYOL은 같은 view끼리 맞추지 않고, 서로 다른 view를 cross prediction한다.

```python
loss_one = self.loss_fn(online_pred_one, target_proj_two.detach())
loss_two = self.loss_fn(online_pred_two, target_proj_one.detach())

loss = loss_one + loss_two
```

- `image_one` 의 online prediction → `image_two` 의 target projection 예측
- `image_two` 의 online prediction → `image_one` 의 target projection 예측
- 두 방향의 loss를 더해 [symmetric loss](/notes/machine-learning/core-concepts/symmetric-loss/)를 만든다.

---

## Loss 함수

```python
def loss_fn(self, x, y):
    x = F.normalize(x, dim=-1, p=2)
    y = F.normalize(y, dim=-1, p=2)
    loss = 2 - 2 * (x * y).sum(dim=-1)
    return loss.mean()
```

- 두 벡터를 L2 normalize한다.
- 정규화된 벡터의 내적은 cosine similarity가 된다.
- 따라서 `2 - 2 * cosine_similarity` 는 normalized L2 loss와 같은 형태이다.

$$
\left\| \bar{x} - \bar{y} \right\|_2^2
= 2 - 2 \cdot \langle \bar{x}, \bar{y} \rangle
$$

> SimCLR/MoCo는 `cross_entropy` 기반 InfoNCE를 쓰지만, BYOL은 negative sample 없이 두 positive view의 representation을 직접 맞춘다.

---

## Momentum Update

학습 루프에서 online network를 먼저 gradient로 업데이트한 뒤, target network를 EMA로 업데이트한다.

```python
loss.backward()
optimizer.step()
model.module.update_moving_average()
```

실제 EMA 업데이트는 아래 함수에서 수행된다.

```python
def update_moving_average(ema_updater, ma_model, current_model):
    for current_params, ma_params in zip(current_model.parameters(), ma_model.parameters()):
        old_weight, up_weight = ma_params.data, current_params.data
        ma_params.data = ema_updater.update_average(old_weight, up_weight)
```

$$
\xi \leftarrow \tau \xi + (1 - \tau)\theta
$$

- `current_model`: online encoder
- `ma_model`: target encoder
- `beta`: momentum coefficient

> 중요한 점: target network가 online network를 momentum으로 따라간다. Online network가 momentum update로 학습되는 것이 아니다.

---

## Data Augmentation

BYOL도 SimCLR처럼 하나의 이미지에서 두 view를 만든다.

```python
train_dataset = datasets.ImageFolder(
    traindir,
    TwoCropsTransform(transforms.Compose(augmentation))
)
```

`TwoCropsTransform` 은 같은 이미지에 augmentation을 두 번 적용한다.

```python
class TwoCropsTransform:
    def __call__(self, x):
        q = self.base_transform(x)
        k = self.base_transform(x)
        return q, k
```

사용된 augmentation은 다음과 같다.

- `RandomResizedCrop`
- `ColorJitter`
- `RandomGrayscale`
- `GaussianBlur`
- `RandomHorizontalFlip`
- `Solarization`
- `Normalize`

---

## 학습 파이프라인

1. DDP 환경을 초기화한다.
2. `BYOL()` 모델을 생성한다.
3. 하나의 이미지에서 두 augmented view를 만든다.
4. Forward에서 online prediction과 target projection을 계산한다.
5. [Symmetric BYOL loss](/notes/machine-learning/core-concepts/symmetric-loss/)를 계산한다.
6. `loss.backward()` 와 `optimizer.step()` 으로 online network를 업데이트한다.
7. `update_moving_average()` 로 target network를 EMA 업데이트한다.
8. 최종적으로 online encoder를 downstream task에 사용한다.

---

## SimCLR vs BYOL 코드 구조 비교

| 항목 | SimCLR | BYOL |
|---|---|---|
| 입력 | 두 augmented view | 두 augmented view |
| 네트워크 | 하나의 shared encoder | online encoder + target encoder |
| Projection head | 있음 | 있음 |
| Predictor | 없음 | online branch에만 있음 |
| Loss | InfoNCE / cross entropy | normalized L2 / negative cosine |
| Negative sample | 배치 내부의 다른 이미지 | 사용하지 않음 |
| Target update | 해당 없음 | EMA |
| Batch size 의존성 | 큼 | 비교적 작음 |

---

## 코드상 주의할 점

구현 코드를 읽을 때 주의할 부분이다.

| 위치 | 현재 코드 | 정리 |
|---|---|---|
| Target 초기화 | online과 target을 따로 생성 | 원래 BYOL은 target을 online 가중치로 초기화한 뒤 EMA로 갱신하는 것이 일반적 |
| `GaussianBlur` | `GaussianBlur([.1, 2.])` 로 호출하지만 클래스 내부는 확률 `p` 처럼 비교 | 현재 형태는 실행 시 타입 오류가 날 수 있으므로, sigma range를 받는 blur 클래스로 고치는 편이 안전 |
| 최종 저장 | `online_encoder.state_dict()` 저장 | 현재 `fc`에 projector가 포함되어 있으므로 downstream에서 순수 backbone만 쓸 때는 `fc` 처리에 주의 |

---

ResNet 같은 backbone을 커스텀할 때는 마지막 FC layer 직전 feature dimension을 정확히 알아야 한다.
ResNet-50의 경우 기본적으로 마지막 hidden feature dimension은 `2048` 이며, 이 값을 기준으로 projection head를 구성한다.

---

---

## 관련 개념
- [SSL Overview](/notes/machine-learning/ssl/ssl-overview/)
- [MoCo](/notes/machine-learning/ssl/moco/)
- [SimSiam](/notes/machine-learning/ssl/simsiam/)
