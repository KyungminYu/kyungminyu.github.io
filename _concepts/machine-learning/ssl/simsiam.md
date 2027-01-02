---
title: "SimSiam"
permalink: /notes/machine-learning/ssl/simsiam/
source_note: "Machine Learning/SSL/SimSiam.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# SimSiam (Simple Siamese Representation Learning)

## SimSiam 개요

SimSiam(Simple Siamese Network)은 BYOL에서 사용했던 **momentum encoder 없이도** positive pair만으로 self-supervised representation을 학습할 수 있음을 보인 방법론이다.

- Negative sample을 명시적으로 사용하지 않는다.
- Momentum encoder도 사용하지 않는다.
- 하나의 encoder를 공유해서 두 augmented view를 처리한다.
- **predictor** 와 **stop-gradient** 로 비대칭성을 만들어 collapse를 방지한다.

> SimSiam의 핵심 질문: **BYOL에서 momentum encoder가 정말 collapse 방지에 필수적인가?**

---

## BYOL 복습

BYOL에서는 collapsing problem을 해결하기 위해 다음 구조를 사용했다.

| 구성 | 역할 |
|---|---|
| **Online Network** | gradient descent로 직접 학습되는 네트워크 |
| **Target Network** | online network가 예측해야 할 target representation 생성 |
| **Momentum Update** | target network를 online network의 EMA로 천천히 갱신 |
| **Stop-gradient** | target branch로 gradient가 흐르지 않게 차단 |
| **Predictor** | online branch에만 존재하는 비대칭 모듈 |

Target network는 gradient로 직접 업데이트되지 않고, online network를 천천히 따라간다.

```text
target <- tau * target + (1 - tau) * online
```

여기서 stop-gradient와 momentum update는 같은 역할이 아니다.

- **stop-gradient**: target 쪽으로 gradient가 흐르지 않게 막는다.
- **momentum update**: target network를 gradient 대신 EMA로 갱신한다.

BYOL은 이 구조를 통해 positive pair만 사용하는 상황에서도 모든 representation이 같은 값으로 무너지는 collapse를 피한다.

---

## SimSiam의 문제의식

BYOL의 결과를 보면 자연스럽게 다음 질문이 생긴다.

> Target network를 momentum으로 업데이트하지 않아도 collapse를 피할 수 있을까?

SimSiam은 이 질문에서 출발한다. 실제로 SimSiam은 **momentum encoder 없이 stop-gradient와 predictor만으로도 collapse를 피할 수 있음** 을 실험적으로 보였다.

---

## Method

### 1) Shared Encoder & Projector

SimSiam은 BYOL처럼 online encoder와 target encoder를 따로 두지 않는다. 대신 두 augmented view를 **같은 encoder와 projector** 에 통과시킨다.

```text
x1 -> encoder -> projector -> z1
x2 -> encoder -> projector -> z2
```

- `x1`, `x2`: 같은 원본 이미지에서 나온 두 augmented view
- `z1`, `z2`: encoder와 projector를 통과한 projection

### 2) Predictor

Predictor는 projection `z` 를 target 쪽 representation에 맞추기 위한 prediction `p` 로 변환한다.

```text
z1 -> predictor -> p1
z2 -> predictor -> p2
```

전체 흐름은 다음과 같다.

```text
x1 -> encoder -> projector -> z1 -> predictor -> p1
x2 -> encoder -> projector -> z2 -> predictor -> p2
```

Predictor는 SimSiam에서 중요한 비대칭성을 만든다. Predictor가 없으면 두 branch가 사실상 같은 구조로 서로를 맞추는 형태가 되어 collapse를 피하기 어렵다.

### 3) Stop-gradient

Loss를 계산할 때 한쪽 branch의 projection에는 stop-gradient를 적용한다.

```text
D(p1, stopgrad(z2))
```

즉 `z2` 는 loss 계산의 target으로 사용되지만, 그쪽으로 gradient가 흐르지 않는다.

대칭 방향까지 포함하면 전체 loss는 다음과 같다.

$$
\mathcal{L}
= \frac{1}{2}D(p_1, \operatorname{sg}(z_2))
+ \frac{1}{2}D(p_2, \operatorname{sg}(z_1))
$$

> SimSiam에서 target은 별도 momentum encoder의 출력이 아니라, **같은 encoder에서 나온 projection을 stop-gradient로 고정한 값** 이다.

---

## BYOL vs SimSiam

| 항목 | BYOL | SimSiam |
|---|---|---|
| Negative sample | 사용하지 않음 | 사용하지 않음 |
| Target encoder | 있음 | 없음 |
| Momentum update | 사용 | 사용하지 않음 |
| Stop-gradient | 사용 | 사용 |
| Predictor | online branch에만 있음 | prediction branch에 있음 |
| 비대칭성 | online/target 분리 + predictor | predictor + stop-gradient |
| Target | momentum encoder의 projection | 같은 encoder의 projection에 stop-gradient |
| 구현 복잡도 | 상대적으로 높음 | 상대적으로 단순 |

BYOL은 online network와 target network를 모두 관리해야 한다. 반면 SimSiam은 하나의 encoder를 공유하므로 구조가 더 단순하다.

---

## Loss 차이

BYOL과 SimSiam은 표현은 다르지만, normalize된 vector 기준으로는 비슷한 목적을 가진 loss를 사용한다.

### BYOL: Normalized L2 Loss

BYOL은 보통 normalize된 prediction과 target 사이의 L2 loss를 사용한다.

```text
|| normalize(p) - normalize(z) ||^2
```

### SimSiam: Negative Cosine Similarity

SimSiam은 negative cosine similarity를 사용한다.

```text
- normalize(p) · normalize(z)
```

두 벡터 $a$, $b$ 가 L2 normalize되어 있다면 다음 관계가 성립한다.

$$
\|a - b\|_2^2
= 2 - 2(a \cdot b)
$$

따라서 loss 자체보다 더 중요한 차이는 **target representation을 어떻게 만드는가** 에 있다.

- BYOL: momentum encoder로 천천히 변하는 target을 만든다.
- SimSiam: 같은 encoder의 출력에 stop-gradient를 걸어 현재 step의 target처럼 사용한다.

---

## 정리

- SimSiam은 BYOL에서 momentum encoder를 제거한 구조로 볼 수 있다.
- Negative sample도, momentum update도 사용하지 않는다.
- Collapse 방지의 핵심은 **stop-gradient와 predictor가 만드는 비대칭성** 이다.
- SimSiam은 momentum encoder가 collapse 방지에 반드시 필요한 것은 아님을 보여준다.

---

## Empirical Study 개요

SimSiam 논문의 핵심은 복잡한 이론적 증명보다, **어떤 구성 요소가 collapse를 막는 데 실제로 중요한가** 를 실험적으로 확인한 데 있다.

SimSiam은 BYOL에서 momentum encoder를 제거한 구조이다. 따라서 중요한 질문은 다음과 같다.

> Momentum encoder 없이도 collapse를 막을 수 있다면, 실제로 필요한 요소는 무엇인가?

논문에서는 stop-gradient, predictor, batch size, similarity function, symmetrization 등을 [ablation study](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)로 분석한다.

---

## 1) Stop-gradient

SimSiam에서 가장 중요한 실험은 **stop-gradient를 사용할 때와 사용하지 않을 때** 의 비교이다.

### Stop-gradient가 없는 경우

- 학습 초반부터 negative cosine loss가 최솟값인 `-1`에 빠르게 가까워진다.
- 겉으로 보면 loss가 잘 줄어드는 것처럼 보인다.
- 하지만 실제로는 모든 입력이 거의 같은 representation으로 매핑되는 collapse가 발생한다.

출력 representation의 표준편차를 보면 collapse가 더 명확하다.

- 정상적인 representation: 각 dimension의 출력이 어느 정도 분산을 가진다.
- Collapse된 representation: 출력 표준편차가 `0`에 가까워진다.

즉 stop-gradient가 없으면 모델이 semantic feature를 학습하지 않고, 모든 이미지를 같은 벡터로 보내는 shortcut을 선택한다.

### Stop-gradient가 있는 경우

- Target branch로 gradient가 흐르지 않는다.
- 한쪽 representation을 고정된 target처럼 두고, 다른 branch가 그 target을 따라가도록 학습한다.
- KNN evaluation에서도 학습이 진행될수록 성능이 상승한다.

> SimSiam에서 collapse를 막는 가장 핵심적인 장치는 momentum encoder가 아니라 **stop-gradient** 이다.

---

## 2) Predictor

Predictor 역시 SimSiam에서 중요한 역할을 한다.

```text
encoder -> projector -> z -> predictor -> p
```

Loss는 predictor를 거친 prediction `p` 와 stop-gradient가 적용된 projection `z` 사이에서 계산된다.

```text
D(p1, stopgrad(z2))
```

Predictor가 없으면 두 branch가 같은 encoder/projector 출력끼리만 서로 맞추는 구조가 된다. 이 경우 branch 간 비대칭성이 약해지고 collapse를 피하기 어렵다.

SimSiam의 asymmetry는 다음 두 요소에서 만들어진다.

- **Predictor**: prediction branch에만 추가되는 모듈
- **Stop-gradient**: target branch의 gradient를 차단하는 연산

> Predictor는 단순히 성능을 조금 올리는 보조 모듈이 아니라, SimSiam 구조가 성립하는 데 필요한 핵심 요소에 가깝다.

---

## 3) Batch Size

Contrastive learning에서는 batch size가 negative sample 수와 직접 연결되기 때문에 매우 중요하다. 하지만 SimSiam은 negative sample을 사용하지 않으므로 batch size에 대한 민감도가 상대적으로 작다.

실험 결과는 다음과 같이 정리할 수 있다.

- 일반적으로 batch size가 커질수록 성능이 좋아지는 경향이 있다.
- 하지만 `2048`, `4096`처럼 매우 큰 batch size에서는 성능이 오히려 감소하는 결과도 보고된다.
- 저자들은 이를 SimSiam 구조 자체의 한계라기보다 **SGD optimizer 사용의 영향** 일 수 있다고 설명한다.
- 큰 batch size에서는 LARS 같은 optimizer를 사용하면 성능 저하를 완화할 수 있다.

> SimSiam은 negative sample을 쓰지 않으므로 SimCLR만큼 batch size에 의존하지는 않지만, optimizer와 batch size의 상호작용은 여전히 중요하다.

---

## 4) Similarity Function

SimSiam의 기본 loss는 **negative cosine similarity** 이다.

$$
D(p, z) = - \frac{p}{\|p\|_2} \cdot \frac{z}{\|z\|_2}
$$

논문에서는 cosine similarity 기반 loss와 cross entropy 기반 loss를 비교한다.

- Cosine similarity를 사용했을 때 성능이 더 좋았다.
- Cross entropy를 사용한다고 해서 collapse가 반드시 발생하는 것은 아니다.
- 따라서 similarity function은 성능에 영향을 주지만, collapse 방지의 핵심 원인은 아니다.

> Collapse 방지의 핵심은 similarity function 자체보다 **stop-gradient와 predictor가 만드는 비대칭 구조** 에 있다.

---

## 5) Symmetrization

SimSiam은 한 방향 loss만 쓰지 않고, 두 augmented view가 서로를 예측하도록 양방향 loss를 사용한다.

$$
\mathcal{L}
= \frac{1}{2}D(p_1, \operatorname{sg}(z_2))
+ \frac{1}{2}D(p_2, \operatorname{sg}(z_1))
$$

논문에서는 다음 설정을 비교한다.

| 설정 | 설명 |
|---|---|
| **Asymmetric** | 한 방향 loss만 사용 |
| **Asymmetric × 2** | 한 방향 구조를 두 번 계산하지만 완전한 symmetric 구조는 아님 |
| **Symmetric** | 두 view가 서로를 예측하도록 양방향 loss 사용 |

실험 결과, symmetric 구조가 가장 좋은 성능을 보였다.

> 두 augmented view를 모두 prediction branch와 target branch로 사용하면 더 풍부한 학습 신호를 얻을 수 있다.

---

## EM Algorithm 관점

논문에서는 SimSiam을 **EM(Expectation-Maximization) 알고리즘과 유사한 관점** 으로 해석할 수 있다고 설명한다.

핵심은 한쪽 representation을 잠시 고정하고, 다른 쪽 prediction이 그 값을 따라가도록 업데이트하는 것이다.

```text
prediction -> stopgrad(target)
```

이를 단계적으로 보면 다음과 같다.

1. 현재 encoder로 target representation `z` 를 만든다.
2. `stop-gradient` 로 target representation을 고정한다.
3. Predictor를 지난 prediction `p` 가 target `z` 를 따라가도록 encoder와 predictor를 업데이트한다.
4. 업데이트된 encoder로 다음 step에서 새로운 target representation을 만든다.

BYOL처럼 momentum encoder를 따로 두지는 않지만, stop-gradient를 통해 매 step에서 target 역할을 하는 출력을 만든다고 볼 수 있다.

---

## 정리

- Stop-gradient가 없으면 loss는 좋아 보일 수 있지만 실제로는 collapse가 발생한다.
- Predictor는 SimSiam의 비대칭성을 만드는 핵심 요소이다.
- Batch size가 커지면 대체로 성능이 좋아지지만, 매우 큰 batch에서는 optimizer의 영향을 받을 수 있다.
- Similarity function은 성능에 영향을 주지만, collapse 방지의 핵심은 아니다.
- [Symmetric loss](/notes/machine-learning/core-concepts/symmetric-loss/)를 사용하는 것이 가장 좋은 성능을 보인다.

결국 SimSiam은 momentum encoder 없이도 학습이 가능하지만, **stop-gradient와 predictor가 만드는 비대칭성** 은 반드시 필요하다.

### Prediction MLP Ablation 및 EM 관점 수식 (이미지 요약)
- **Prediction MLP $h$ Ablation** (ImageNet 100-epoch linear evaluation):
  - `baseline` ($lr$ with cosine decay): **67.7%**
  - `(a) no pred. MLP`: **0.1%** (collapse 발생)
  - `(b) fixed random init.`: **1.5%**
  - `(c) lr not decayed`: **68.1%**
- **EM-like Alternating Algorithm**:
  - 목적함수: $\min_{\theta, \eta} \mathcal{L}(\theta, \eta)$, 여기서 $\mathcal{L}(\theta, \eta) = \mathbb{E}_{x, \mathcal{T}}\left[\|\mathcal{F}_\theta(\mathcal{T}(x)) - \eta_x\|_2^2\right]$ ($\mathcal{F}_\theta$: ResNet-50 + predictor, $\mathcal{T}$: augmentation, $\eta_x$: 이미지 $x$의 평균 표현)
  - 교대 업데이트: $\theta^t \leftarrow \arg\min_\theta \mathcal{L}(\theta, \eta^{t-1})$, $\eta^t \leftarrow \arg\min_\eta \mathcal{L}(\theta^t, \eta) \implies \eta_x^t \leftarrow \mathbb{E}_{\mathcal{T}}[\mathcal{F}_{\theta^t}(\mathcal{T}(x))]$

---

# 구현 코드 설명 (`code/train_simsiam.py`)

## Method Code 설명

`SimSiam.forward(x1, x2)` 내부 동작을 단계별로 살펴본다.
여기서 `x1`, `x2` 는 하나의 원본 이미지에 서로 다른 augmentation을 적용한 두 view이다.

SimSiam은 BYOL과 달리 target encoder나 momentum update를 사용하지 않는다. 대신 같은 encoder를 공유하고, loss 계산 시 한쪽 projection에 `detach()` 를 적용하여 stop-gradient를 구현한다.

---

## 모델 구성

### 1) Encoder + Projector

코드에서는 ResNet-50을 encoder로 사용하고, 마지막 `fc` layer를 3-layer projector로 교체한다.

```python
self.encoder = torchvision.models.resnet50(num_classes=dim, zero_init_residual=True)

prev_dim = self.encoder.fc.weight.shape[1]
self.encoder.fc = nn.Sequential(
    nn.Linear(prev_dim, prev_dim, bias=False),
    nn.BatchNorm1d(prev_dim),
    nn.ReLU(inplace=True),
    nn.Linear(prev_dim, prev_dim, bias=False),
    nn.BatchNorm1d(prev_dim),
    nn.ReLU(inplace=True),
    self.encoder.fc,
    nn.BatchNorm1d(dim, affine=False)
)
self.encoder.fc[6].bias.requires_grad = False
```

- `prev_dim`: ResNet-50의 마지막 FC layer 직전 feature dimension, 기본값은 `2048`
- Projector 구조: Linear → BN → ReLU → Linear → BN → ReLU → Linear → BN
- 마지막 BN은 `affine=False` 로 설정되어 scale/bias 파라미터를 학습하지 않는다.
- `self.encoder.fc[6].bias.requires_grad = False` 는 마지막 Linear 뒤에 BN이 오기 때문에 bias를 사용하지 않도록 처리한 것이다.

> SimSiam에서 downstream task에 사용할 representation은 projector 이후 값이 아니라, 일반적으로 projector 이전의 backbone feature이다.

### 2) Predictor

Predictor는 projection `z` 를 prediction `p` 로 변환한다.

```python
self.predictor = nn.Sequential(
    nn.Linear(dim, pred_dim, bias=False),
    nn.BatchNorm1d(pred_dim),
    nn.ReLU(inplace=True),
    nn.Linear(pred_dim, dim)
)
```

- Projector 출력 dimension: `dim`
- Predictor hidden dimension: `pred_dim`
- Predictor는 SimSiam의 비대칭성을 만드는 핵심 모듈이다.

---

## Forward 흐름

### 1) 두 view의 projection 계산

두 augmented view를 같은 encoder에 통과시킨다.

```python
z1 = self.encoder(x1)  # NxC
z2 = self.encoder(x2)  # NxC
```

- `z1`, `z2` 는 encoder와 projector를 모두 통과한 projection이다.
- BYOL과 달리 별도의 target encoder가 없다.

### 2) Predictor 통과

각 projection을 predictor에 넣어 prediction을 만든다.

```python
p1 = self.predictor(z1)  # NxC
p2 = self.predictor(z2)  # NxC
```

전체 구조는 다음과 같다.

```text
x1 -> encoder/projector -> z1 -> predictor -> p1
x2 -> encoder/projector -> z2 -> predictor -> p2
```

### 3) Stop-gradient 적용

코드에서는 `.detach()` 로 stop-gradient를 구현한다.

```python
loss = self.sim(z1.detach(), p2) / 2 + self.sim(z2.detach(), p1) / 2
return -loss.mean()
```

이 식은 다음 [symmetric loss](/notes/machine-learning/core-concepts/symmetric-loss/)와 대응된다.

$$
\mathcal{L}
= \frac{1}{2}D(p_1, \operatorname{sg}(z_2))
+ \frac{1}{2}D(p_2, \operatorname{sg}(z_1))
$$

코드에서는 `sim(z1.detach(), p2)` 와 `sim(z2.detach(), p1)` 로 계산한 cosine similarity에 마이너스를 붙여 negative cosine loss로 만든다.

---

## Similarity / Loss 함수

```python
def sim(self, x, y):
    x = F.normalize(x, dim=1)
    y = F.normalize(y, dim=1)
    return torch.sum(x * y, dim=1, keepdim=True)
```

- 두 벡터를 L2 normalize한다.
- 정규화된 벡터의 내적은 cosine similarity가 된다.
- `forward` 에서는 이 similarity의 음수를 loss로 사용한다.

```python
return -loss.mean()
```

즉 최종 목적은 positive pair의 cosine similarity를 최대화하는 것이다.

$$
D(p, z) = - \frac{p}{\|p\|_2} \cdot \frac{z}{\|z\|_2}
$$

> Negative sample을 사용하지 않으므로 cross entropy 기반 InfoNCE가 아니라, positive pair 사이의 negative cosine similarity를 최소화한다.

---

## Data Augmentation

SimSiam도 SimCLR, BYOL처럼 하나의 이미지에서 두 augmented view를 만든다.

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
2. `SimSiam` 모델을 생성한다.
3. 하나의 이미지에서 두 augmented view를 만든다.
4. Forward에서 `z1`, `z2`, `p1`, `p2` 를 계산한다.
5. 한쪽 projection에 `detach()` 를 적용하여 stop-gradient를 구현한다.
6. [Symmetric negative cosine loss](/notes/machine-learning/core-concepts/symmetric-loss/)를 계산한다.
7. `loss.backward()` 와 `optimizer.step()` 으로 encoder, projector, predictor를 업데이트한다.
8. 최종적으로 pre-trained backbone을 downstream task에 사용한다.

```python
loss = model(images[0], images[1])

optimizer.zero_grad()
loss.backward()
optimizer.step()
```

BYOL과 달리 학습 루프에 `update_moving_average()` 같은 momentum update 단계가 없다.

---

## SimCLR / BYOL / SimSiam 코드 구조 비교

| 항목 | SimCLR | BYOL | SimSiam |
|---|---|---|---|
| 입력 | 두 augmented view | 두 augmented view | 두 augmented view |
| Encoder | shared encoder | online + target encoder | shared encoder |
| Projector | 있음 | 있음 | 있음 |
| Predictor | 없음 | online branch에만 있음 | 있음 |
| Target encoder | 없음 | 있음 | 없음 |
| Momentum update | 없음 | target EMA update | 없음 |
| Stop-gradient | 없음 | target branch | projection target |
| Loss | InfoNCE | normalized L2 / negative cosine | negative cosine |
| Negative sample | 배치 내부 사용 | 사용하지 않음 | 사용하지 않음 |
| Collapse 방지 | negative pair | EMA target + predictor + stop-gradient | predictor + stop-gradient |

---

## 코드상 주의할 점

현재 `train_simsiam.py` 를 읽을 때 주의할 부분이다.

| 위치 | 현재 코드 | 정리 |
|---|---|---|
| 모델 생성 | `model = SimSiam(args)` | 현재 `SimSiam.__init__(dim=2048, pred_dim=512)` 시그니처와 맞지 않는다. `SimSiam(dim=args.dim, pred_dim=args.pred_dim)` 형태가 자연스럽다. |
| 최종 저장 | `model.module.backbone.state_dict()` | 현재 클래스에는 `backbone` attribute가 없다. 실제로는 `encoder` 를 저장하거나, projector를 제외한 backbone만 따로 저장하도록 정리해야 한다. |
| `GaussianBlur` | `GaussianBlur([.1, 2.])` 로 호출하지만 클래스 내부는 확률 `p` 처럼 비교 | 현재 형태는 실행 시 타입 오류가 날 수 있다. sigma range를 받는 blur 클래스로 고치거나, 호출부를 확률 값으로 맞춰야 한다. |

---

## 실제 코드 핵심 부분

```python
class SimSiam(nn.Module):
    def __init__(self, dim=2048, pred_dim=512):
        super(SimSiam, self).__init__()
        self.encoder = torchvision.models.resnet50(num_classes=dim, zero_init_residual=True)

        prev_dim = self.encoder.fc.weight.shape[1]
        self.encoder.fc = nn.Sequential(
            nn.Linear(prev_dim, prev_dim, bias=False),
            nn.BatchNorm1d(prev_dim),
            nn.ReLU(inplace=True),
            nn.Linear(prev_dim, prev_dim, bias=False),
            nn.BatchNorm1d(prev_dim),
            nn.ReLU(inplace=True),
            self.encoder.fc,
            nn.BatchNorm1d(dim, affine=False)
        )
        self.encoder.fc[6].bias.requires_grad = False

        self.predictor = nn.Sequential(
            nn.Linear(dim, pred_dim, bias=False),
            nn.BatchNorm1d(pred_dim),
            nn.ReLU(inplace=True),
            nn.Linear(pred_dim, dim)
        )

    def forward(self, x1, x2):
        z1 = self.encoder(x1)
        z2 = self.encoder(x2)

        p1 = self.predictor(z1)
        p2 = self.predictor(z2)

        loss = self.sim(z1.detach(), p2) / 2 + self.sim(z2.detach(), p1) / 2
        return -loss.mean()

    def sim(self, x, y):
        x = F.normalize(x, dim=1)
        y = F.normalize(y, dim=1)
        return torch.sum(x * y, dim=1, keepdim=True)
```

---

train_simsiam.py

---

## 관련 개념
- [SSL Overview](/notes/machine-learning/ssl/ssl-overview/)
- [BYOL](/notes/machine-learning/ssl/byol/)
- [Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)
