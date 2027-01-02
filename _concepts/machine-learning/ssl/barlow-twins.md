---
title: "Barlow Twins"
permalink: /notes/machine-learning/ssl/barlow-twins/
source_note: "Machine Learning/SSL/Barlow Twins.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# Barlow Twins (Self-Supervised Learning via Redundancy Reduction)

## Barlow Twins 개요

Barlow Twins는 **Self-Supervised Learning via Redundancy Reduction** 논문에서 제안된 non-contrastive SSL 방법이다.

핵심 아이디어는 두 augmented view의 embedding을 서로 비슷하게 만들면서, embedding의 각 feature dimension이 서로 중복된 정보를 담지 않도록 만드는 것이다.

> Barlow Twins의 목표: **positive pair는 같게 만들고, feature dimension 사이의 redundancy는 줄인다.**

---

## 기존 SSL 방법들의 한계

현대적인 image SSL은 크게 다음 흐름으로 볼 수 있다.

| 계열 | 대표 방법 | 핵심 장치 | 한계 |
|---|---|---|---|
| Contrastive | SimCLR, MoCo | positive pair는 가깝게, negative pair는 멀게 | negative sample 구성에 의존 |
| Non-contrastive asymmetric | BYOL, SimSiam | predictor, stop-gradient, momentum encoder 등 | collapse 방지를 위한 비대칭 구조가 필요 |
| Redundancy reduction | Barlow Twins | cross-correlation matrix를 identity에 가깝게 | feature redundancy 제어가 핵심 |

SimCLR은 같은 이미지의 두 view를 positive pair로 보고, 다른 이미지들을 negative pair로 사용한다. 따라서 batch 안에 충분한 negative sample이 있어야 성능이 좋아지는 경향이 있다.

MoCo는 queue와 momentum encoder를 사용해서 큰 batch 없이도 많은 negative sample을 활용한다. 다만 여전히 contrastive learning이므로 negative sample 자체는 필요하다.

BYOL과 SimSiam은 negative sample 없이도 학습할 수 있음을 보였지만, 단순히 positive pair만 맞추면 모든 이미지가 같은 representation으로 수렴하는 **collapse** 문제가 생긴다. 이를 막기 위해 BYOL은 momentum encoder와 predictor를 사용하고, SimSiam은 stop-gradient와 predictor를 사용한다.

다만 non-contrastive SSL이 항상 asymmetric 구조를 요구하는 것은 아니다. BYOL과 SimSiam은 비대칭 구조를 쓰지만, Barlow Twins는 symmetric twin network 구조에서도 collapse를 피하도록 설계되었다.

---

## Barlow Twins가 제안하는 해결책

Barlow Twins는 negative sample, predictor, stop-gradient, momentum encoder 없이 학습한다.

구조는 단순하다.

```text
image x
   ├─ augmentation A -> encoder -> projector -> zA
   └─ augmentation B -> encoder -> projector -> zB

zA, zB 사이의 cross-correlation matrix C를 계산
C가 identity matrix I에 가까워지도록 loss 계산
```

두 branch는 같은 encoder와 projector를 공유한다. 즉, BYOL처럼 online network와 target network가 따로 있는 구조가 아니고, SimSiam처럼 한쪽 branch에만 predictor를 붙이는 구조도 아니다.

---

## Redundancy Reduction

Redundancy reduction은 representation의 여러 feature dimension이 서로 같은 정보를 반복해서 담지 않도록 만드는 것이다.

예를 들어 어떤 embedding dimension들이 항상 같이 커진다고 하자.

```text
feature 1: 털이 있다
feature 2: 네 발이 있다
feature 3: 귀엽다
```

이 feature들이 데이터 전체에서 거의 같은 패턴으로 움직인다면, 모델 입장에서는 여러 차원을 쓰고 있지만 실제로는 비슷한 정보만 반복해서 표현하는 셈이다. Barlow Twins는 이런 feature dimension 간 상관관계를 낮추어 각 차원이 가능한 한 다른 정보를 담도록 유도한다.

> 중요한 점: redundancy reduction은 "샘플끼리 다르게 만들기"가 아니라, **embedding의 feature dimension들이 서로 덜 중복되게 만들기**에 가깝다.

---

## Cross-Correlation Matrix

Barlow Twins는 두 view에서 얻은 embedding `zA`, `zB`로 cross-correlation matrix `C`를 만든다.

수식은 다음과 같다.

```text
C_ij = sum_b zA_{b,i} zB_{b,j}
       / sqrt(sum_b (zA_{b,i})^2) sqrt(sum_b (zB_{b,j})^2)
```

여기서 인덱스의 의미가 중요하다.

| 기호 | 의미 |
|---|---|
| `A`, `B` | 서로 다른 augmentation branch |
| `b` | batch sample index |
| `i`, `j` | feature dimension index |
| `z` | projector를 통과한 embedding |

`i`, `j`는 이미지 샘플 인덱스가 아니라 **embedding feature dimension 인덱스**이다. 샘플 인덱스는 `b`이다. 따라서 `C_ij`는 view A의 `i`번째 feature dimension과 view B의 `j`번째 feature dimension이 batch 전체에서 얼마나 같이 움직이는지를 나타낸다.

---

## Barlow Twins Loss

Barlow Twins의 목표는 cross-correlation matrix `C`를 identity matrix `I`에 가깝게 만드는 것이다.

```text
L_BT = sum_i (1 - C_ii)^2 + lambda * sum_i sum_{j != i} C_ij^2
```

두 항의 의미는 다음과 같다.

| 항 | 목표 | 의미 |
|---|---|---|
| On-diagonal term | `C_ii -> 1` | 같은 feature dimension은 두 view에서 비슷해야 함 |
| Off-diagonal term | `C_ij -> 0` | 서로 다른 feature dimension은 중복되지 않아야 함 |

대각 성분을 1로 만들면 같은 이미지의 두 augmented view가 같은 정보를 보존하게 된다. 이것이 **invariance term**이다.

비대각 성분을 0으로 만들면 서로 다른 feature dimension이 같은 정보를 반복해서 담지 않게 된다. 이것이 **redundancy reduction term**이다.

---

## 왜 Collapse를 피할 수 있는가

모든 이미지가 같은 embedding으로 collapse되면 batch 안에서 feature의 분산이 사라진다. 그러면 cross-correlation matrix가 identity matrix가 될 수 없다.

Barlow Twins는 다음 두 조건을 동시에 요구한다.

1. 같은 feature dimension은 두 view에서 강하게 대응되어야 한다.
2. 서로 다른 feature dimension은 서로 decorrelation되어야 한다.

따라서 단순히 모든 샘플을 같은 벡터로 보내는 해는 loss를 잘 줄일 수 없다.

> 핵심: Barlow Twins는 negative pair로 샘플들을 밀어내는 대신, feature dimension 간 correlation 구조를 제어해서 collapse를 막는다.

---

## Batch Dimension Normalization

Barlow Twins에서는 embedding을 **feature dimension 방향으로 normalize하는 것이 아니라, batch dimension 기준으로 normalize**한다.

즉, 각 feature dimension마다 batch 안의 평균과 표준편차를 이용해 정규화한다.

```text
z_norm[:, i] = (z[:, i] - mean(z[:, i])) / std(z[:, i])
```

SimCLR/BYOL처럼 각 샘플 벡터를 feature dimension 기준으로 L2 normalize해서 cosine similarity를 계산하는 방식과 다르다.

이 차이가 중요한 이유는 Barlow Twins가 sample-wise similarity matrix가 아니라, **feature-wise cross-correlation matrix**를 보기 때문이다.

---

## SimCLR과 Barlow Twins 비교

| 항목 | SimCLR | Barlow Twins |
|---|---|---|
| 비교 단위 | sample 간 similarity | feature dimension 간 correlation |
| negative sample | 사용 | 사용하지 않음 |
| loss | InfoNCE | cross-correlation identity matching |
| batch size 영향 | 큼 | 상대적으로 작음 |
| 핵심 목표 | positive는 가깝게, negative는 멀게 | positive view는 같게, feature redundancy는 작게 |

SimCLR은 `2N x 2N` sample similarity matrix를 만들고, 같은 이미지의 두 view를 제외한 나머지를 negative로 사용한다.

Barlow Twins는 `D x D` feature correlation matrix를 만들고, 이 행렬이 identity matrix가 되도록 학습한다.

```text
SimCLR: sample-wise comparison
Barlow Twins: feature-wise comparison
```

---

## 핵심 체크포인트

- Barlow Twins가 "large batch가 전혀 필요 없다"는 뜻은 아니다.
- 논문 기본 실험은 큰 batch를 사용하지만, [ablation](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)에서 batch size 256까지 줄여도 성능 저하가 작다는 점을 보였다.
- Barlow Twins는 predictor head가 없다.
- downstream task에 사용하는 것은 보통 projector output `z`가 아니라 encoder representation `h`이다.
- projector output dimension을 크게 할수록 성능이 좋아지는 경향을 보였다.
- augmentation은 여전히 중요하다. Barlow Twins는 negative sample에는 덜 의존하지만, 좋은 positive pair를 만들기 위한 augmentation에는 민감하다.

---

## 요약

Barlow Twins는 positive pair만 사용하는 non-contrastive SSL 방법이다. BYOL/SimSiam처럼 asymmetric 구조를 추가하는 대신, 두 view의 embedding으로 만든 cross-correlation matrix를 identity matrix에 가깝게 만든다.

대각 성분은 같은 feature가 두 view에서 일관되게 나타나도록 만들고, 비대각 성분은 서로 다른 feature dimension이 중복된 정보를 담지 않도록 만든다.

결국 Barlow Twins의 핵심은 다음 한 문장으로 정리할 수 있다.

> **같은 이미지의 두 view는 같게 표현하되, representation 내부의 feature dimension들은 서로 다른 정보를 담게 하자.**

### 수식 및 구현 세부 사항 (이미지 요약)
- **Cross-Correlation Matrix**:
  $$\mathcal{C}_{ij} \triangleq \frac{\sum_b z_{b,i}^A z_{b,j}^B}{\sqrt{\sum_b (z_{b,i}^A)^2}\sqrt{\sum_b (z_{b,j}^B)^2}}$$
- **Barlow Twins Loss**:
  $$\mathcal{L}_{\mathcal{BT}} \triangleq \underbrace{\sum_i (1 - \mathcal{C}_{ii})^2}_{\text{invariance term}} + \lambda \underbrace{\sum_i \sum_{j \neq i} \mathcal{C}_{ij}^2}_{\text{redundancy reduction term}}$$
- **세부 구조 및 설정**: Encoder(`GAP: 2048`) → Projector(`FC: 8192 → FC: 8192 → FC: 8192`), LARS optimizer with cosine decay, `1000 epochs`, `batch size 256` (ablation 기준; 기본 2048), $\lambda = 5 \cdot 10^{-3}$.

---

## Barlow Twins 실험과 [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)

Barlow Twins 논문의 실험은 단순히 성능을 보여주는 데서 끝나지 않는다. 논문의 핵심 주장은 다음과 같다.

> Negative sample, predictor, stop-gradient, momentum encoder 없이도 redundancy reduction loss만으로 좋은 representation을 학습할 수 있다.

따라서 실험은 이 주장을 검증하는 방향으로 구성된다.

---

## Implementation Details

### 1. Augmentation

Barlow Twins는 하나의 이미지에서 두 개의 augmented view를 만든다.

논문에서 사용한 augmentation은 BYOL과 유사하다.

- random crop and resize
- horizontal flip
- color jitter
- grayscale
- Gaussian blur
- solarization

> 중요한 점: Barlow Twins는 negative sample은 사용하지 않지만, 두 view가 어떤 변환을 거쳐 만들어지는지는 여전히 매우 중요하다.

### 2. Architecture

기본 구조는 다음과 같다.

```text
image
 -> ResNet-50 encoder
 -> representation h
 -> projector MLP
 -> embedding z
 -> Barlow Twins loss
```

논문 기준 구조는 다음과 같다.

```text
ResNet-50 backbone output: 2048
Projector: 8192 -> 8192 -> 8192
```

첫 두 projector layer 뒤에는 BatchNorm과 ReLU가 붙는다. 마지막 projector output `z`는 loss 계산에 사용된다.

> downstream task에 사용하는 feature는 보통 projector output `z`가 아니라, encoder output인 representation `h`이다.

### 3. Optimization

논문 기준 학습 세팅은 다음과 같다.

| 항목 | 설정 |
|---|---|
| optimizer | LARS |
| epochs | 1000 |
| batch size | 2048 |
| learning rate schedule | warm-up + cosine decay |
| lambda | 약 `5e-3` |
| backbone | ResNet-50 |

논문 기본 학습은 batch size 2048을 사용했고, [ablation](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)에서 batch size 256까지 줄여도 성능 저하가 작다는 것을 보였다.

강의 코드 `train_barlowtwins.py`는 논문을 단순화한 구현에 가깝다. 예를 들어 optimizer가 LARS가 아니라 SGD이고, epoch도 기본값 100으로 설정되어 있다.

---

## 평가 실험

Barlow Twins는 크게 네 가지 방식으로 평가된다.

### 1. Linear Evaluation on ImageNet

SSL로 pre-training한 ResNet-50 backbone을 freeze하고, 위에 linear classifier만 학습한다.

Barlow Twins는 ImageNet linear evaluation에서 top-1 accuracy 약 73.2%를 기록했다. 당시 최고 성능은 아니지만, negative sample이나 asymmetric mechanism 없이 BYOL, SwAV 등과 비교 가능한 성능을 냈다는 점이 중요하다.

### 2. Semi-Supervised Learning on ImageNet

ImageNet label의 일부만 사용해서 fine-tuning한다.

Barlow Twins는 label이 적은 상황, 특히 1% label setting에서 강한 성능을 보였다. 이는 redundancy를 줄인 representation이 적은 라벨로도 downstream task에 잘 적응할 수 있음을 보여준다.

> 표현이 덜 중복되고 다양한 정보를 보존하면, 적은 label로도 classifier가 유용한 decision boundary를 찾기 쉬워진다.

### 3. Transfer Learning: Image Classification

ImageNet에서 self-supervised pre-training한 backbone을 다른 classification dataset으로 옮겨 평가한다.

Barlow Twins는 여러 classification transfer task에서 SOTA를 항상 넘는 것은 아니지만, 기존 강한 SSL 방법들과 comparable한 성능을 보였다.

### 4. Transfer Learning: Detection and Segmentation

Object detection과 semantic segmentation 같은 dense prediction task에도 transfer한다.

이 실험은 Barlow Twins가 단순히 ImageNet classification에만 맞는 feature를 학습한 것이 아니라, 위치 정보와 객체 수준 표현에도 유용한 representation을 학습했는지 확인하기 위한 것이다.

---

## [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/) 1: Loss Function

가장 중요한 [ablation](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)은 Barlow Twins loss의 두 항이 각각 필요한지 확인하는 것이다.

```text
L_BT = on-diagonal term + lambda * off-diagonal term
```

| 항 | 제거하면 생기는 문제 |
|---|---|
| on-diagonal term | 두 view의 같은 feature를 맞추는 invariance가 약해짐 |
| off-diagonal term | feature dimension 간 redundancy가 커짐 |

on-diagonal term만 있으면 각 feature가 두 view에서 비슷해지도록 만들 수는 있지만, 여러 dimension이 같은 정보를 중복해서 담는 것을 막기 어렵다.

off-diagonal term은 feature dimension들을 decorrelation한다. 이 항이 Barlow Twins를 단순한 positive-pair matching과 다르게 만드는 핵심이다.

---

## [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/) 2: Robustness to Batch Size

Contrastive learning은 batch size가 줄면 negative sample 수가 줄어 성능이 떨어지기 쉽다.

Barlow Twins는 negative sample을 쓰지 않기 때문에 batch size에 덜 민감하다. 논문에서는 batch size를 256까지 줄여도 성능 저하가 상대적으로 작다는 것을 보였다.

다만 batch statistic을 이용해 cross-correlation을 계산하므로 batch size가 완전히 중요하지 않은 것은 아니다.

> 정리하면 Barlow Twins는 SimCLR보다 batch size 의존도가 낮지만, batch 안의 통계로 `D x D` correlation을 추정하므로 충분한 batch 품질은 여전히 중요하다.

---

## [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/) 3: Removing Augmentations

Barlow Twins는 augmentation 제거에 완전히 강하지 않다.

augmentation은 두 view가 같은 semantic content를 유지하면서도 low-level detail은 달라지도록 만든다. 이 차이를 통해 모델은 색, blur, crop 같은 nuisance factor에는 invariant하고, 객체나 구조 같은 semantic factor는 보존하는 representation을 학습한다.

따라서 augmentation을 약하게 만들거나 제거하면 학습 신호가 약해지고 성능이 떨어진다.

> Barlow Twins는 negative sample에는 덜 의존하지만, augmentation에는 여전히 의존한다.

---

## [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/) 4: Projector Dimensionality

Barlow Twins의 흥미로운 결과 중 하나는 projector output dimension이 커질수록 성능이 좋아진다는 점이다.

SimCLR이나 BYOL은 projector dimension을 키웠을 때 빠르게 성능이 포화되는 경향이 있지만, Barlow Twins는 매우 큰 embedding dimension에서 더 좋은 성능을 보였다.

이유는 Barlow Twins loss가 feature dimension 사이의 redundancy를 직접 줄이는 방식이기 때문이다.

```text
embedding dimension D가 커짐
 -> 더 많은 feature dimension 사용 가능
 -> off-diagonal term이 dimension 간 중복을 억제
 -> 다양한 정보를 분산해서 담기 쉬움
```

하지만 downstream에서는 여전히 projector 이후 `z`보다 backbone representation `h`를 주로 사용한다.

---

## [../Core Concepts/Ablation (Ablation Study)](/notes/machine-learning/core-concepts/ablation-(ablation-study)/) 5: Breaking Symmetry

BYOL과 SimSiam은 collapse를 피하기 위해 predictor, stop-gradient, momentum update 같은 비대칭성을 사용한다.

Barlow Twins 논문에서는 오히려 Barlow Twins에 predictor나 stop-gradient를 추가했을 때 성능이 좋아지는지 확인했다.

결과적으로 Barlow Twins에서는 이런 비대칭 장치가 성능을 개선하지 않았다. 경우에 따라 성능이 떨어졌다.

| setting | 의미 | 결과 |
|---|---|---|
| baseline | symmetric twin network | 가장 안정적 |
| stop-gradient 추가 | 한쪽 branch gradient 차단 | 성능 감소 |
| predictor 추가 | 한쪽 branch에 predictor 추가 | 성능 감소 |
| stop-gradient + predictor | BYOL/SimSiam식 비대칭 | 더 큰 성능 감소 |

> 결론: Barlow Twins의 collapse 방지 장치는 asymmetric architecture가 아니라, cross-correlation matrix를 identity로 만드는 loss 자체이다.

---

## 논문을 읽을 때 봐야 하는 포인트

논문의 실험은 "성능이 좋다"를 말하기 위한 것만은 아니다.

더 중요한 것은 다음 질문들에 답하는 것이다.

1. Negative sample 없이 가능한가?
2. Predictor나 stop-gradient 없이 가능한가?
3. Batch size를 줄여도 안정적인가?
4. Augmentation은 얼마나 중요한가?
5. 큰 projector dimension이 왜 도움이 되는가?
6. 학습된 representation이 다른 task로 transfer되는가?

Barlow Twins는 이 질문들에 대해 다음과 같은 답을 제시한다.

- negative sample 없이 가능하다.
- asymmetric 구조 없이 가능하다.
- batch size에 상대적으로 robust하다.
- augmentation은 여전히 중요하다.
- 큰 embedding dimension이 오히려 도움이 된다.
- classification, detection, segmentation으로 transfer 가능하다.

---

## 요약

Barlow Twins의 실험은 redundancy reduction이 SSL objective로 충분히 강력하다는 것을 보여준다.

특히 중요한 [ablation](/notes/machine-learning/core-concepts/ablation-(ablation-study)/)은 batch size, augmentation, projector dimensionality, symmetry breaking이다. 이 실험들을 통해 Barlow Twins는 기존 contrastive learning의 negative sample 의존도와 BYOL/SimSiam의 asymmetric mechanism 의존도를 모두 줄일 수 있음을 주장한다.

---

# 구현 코드 설명 (`code/train_barlowtwins.py`)

## 전체 학습 흐름

코드의 큰 흐름은 다음과 같다.

```text
1. ImageFolder dataset 로드
2. TwoCropsTransform으로 한 이미지에서 두 augmented view 생성
3. 두 view를 같은 BarlowTwins 모델에 입력
4. backbone + projector로 z1, z2 생성
5. z1, z2의 cross-correlation matrix 계산
6. diagonal은 1, off-diagonal은 0에 가까워지도록 loss 계산
7. loss.backward() 후 optimizer.step()
```

Barlow Twins는 label을 쓰지 않으므로 `ImageFolder`가 반환하는 label `_`는 학습에 사용하지 않는다.

```python
for i, (images, _) in enumerate(tqdm(train_loader)):
    loss = model(images[0], images[1])
```

---

## Data Augmentation

```python
augmentation = [
    transforms.RandomResizedCrop(224, scale=(0.2, 1.)),
    transforms.RandomApply([
        transforms.ColorJitter(0.4, 0.4, 0.4, 0.1)
    ], p=0.8),
    transforms.RandomGrayscale(p=0.2),
    transforms.RandomApply([GaussianBlur([.1, 2.])], p=0.5),
    transforms.RandomHorizontalFlip(),
    Solarization(p=0.2),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
]
```

Barlow Twins도 SimCLR, BYOL처럼 한 이미지에서 두 개의 augmented view를 만든다.

```python
class TwoCropsTransform:
    def __call__(self, x):
        q = self.base_transform(x)
        k = self.base_transform(x)
        return q, k
```

`base_transform`을 두 번 적용하므로 같은 이미지에서 서로 다른 view가 만들어진다.

> 논문에서는 두 branch의 blur/solarization 확률을 다르게 두는 BYOL식 augmentation을 사용한다. 현재 강의 코드는 같은 transform 객체를 두 번 적용하는 단순화된 형태이다.

---

## Model Structure

```python
class BarlowTwins(nn.Module):
    def __init__(self, args):
        super().__init__()
        self.args = args
        self.backbone = torchvision.models.resnet50(zero_init_residual=True)
        self.backbone.fc = nn.Identity()
```

ResNet-50의 마지막 classification layer를 제거하고 backbone feature를 그대로 사용한다.

```text
input image -> ResNet-50 -> h
```

여기서 `h`는 downstream task에 사용할 representation이다.

---

## Projector

```python
sizes = [2048] + list(map(int, args.projector.split('-')))
```

기본값은 다음과 같다.

```python
--projector 8192-8192-8192
```

따라서 projector 구조는 다음과 같다.

```text
2048 -> 8192 -> 8192 -> 8192
```

코드에서는 마지막 layer를 제외한 앞쪽 layer에 `Linear -> BatchNorm -> ReLU`를 붙인다.

```python
for i in range(len(sizes) - 2):
    layers.append(nn.Linear(sizes[i], sizes[i + 1], bias=False))
    layers.append(nn.BatchNorm1d(sizes[i + 1]))
    layers.append(nn.ReLU(inplace=True))
layers.append(nn.Linear(sizes[-2], sizes[-1], bias=False))
```

> Barlow Twins loss에 들어가는 값은 backbone feature `h`가 아니라 projector output `z`이다.

---

## BatchNorm for Cross-Correlation

```python
self.bn = nn.BatchNorm1d(sizes[-1], affine=False)
```

이 BatchNorm은 projector output `z1`, `z2`를 batch dimension 기준으로 정규화하기 위해 사용된다.

`affine=False`이므로 학습 가능한 scale, bias가 없다. 즉, 각 feature dimension을 batch 통계로 표준화하는 역할만 한다.

논문 pseudocode의 다음 부분에 해당한다.

```python
z_a_norm = (z_a - z_a.mean(0)) / z_a.std(0)
z_b_norm = (z_b - z_b.mean(0)) / z_b.std(0)
```

---

## Forward 핵심

```python
def forward(self, y1, y2):
    z1 = self.projector(self.backbone(y1)) # NxD
    z2 = self.projector(self.backbone(y2)) # NxD
```

두 augmented view를 같은 backbone과 projector에 통과시킨다.

```text
y1 -> backbone -> projector -> z1
y2 -> backbone -> projector -> z2
```

두 branch는 weight를 공유한다. 즉, BYOL처럼 online encoder와 target encoder가 따로 있는 것이 아니다.

---

## Cross-Correlation Matrix 계산

```python
c = self.bn(z1).T @ self.bn(z2) # DxD
```

`z1`, `z2`의 shape이 `N x D`라면 다음과 같다.

```text
self.bn(z1).T: D x N
self.bn(z2):   N x D
c:             D x D
```

`c[i, j]`는 view 1의 `i`번째 feature dimension과 view 2의 `j`번째 feature dimension 사이의 batch 기준 correlation을 의미한다.

> 여기서 `i`, `j`는 sample index가 아니라 feature dimension index이다.

---

## Distributed Training에서 all_reduce가 필요한 이유

```python
c.div_(self.args.batch_size)
torch.distributed.all_reduce(c)
```

DDP에서는 각 GPU가 자기 mini-batch만 본다. 하지만 Barlow Twins의 cross-correlation은 전체 global batch 기준으로 계산되어야 한다.

각 GPU에서 local correlation sum을 만든 뒤, `all_reduce`로 모든 GPU의 값을 합친다.

```text
GPU 0: local z1, z2 -> local c
GPU 1: local z1, z2 -> local c
GPU 2: local z1, z2 -> local c
GPU 3: local z1, z2 -> local c

all_reduce -> global c
```

`c.div_(self.args.batch_size)`는 global batch size로 나누는 단계이다. 그 뒤 `all_reduce`로 GPU별 결과를 합치면 전체 batch 기준 cross-correlation matrix가 된다.

---

## Loss 계산

```python
on_diag = torch.diagonal(c).add_(-1).pow_(2).sum()
off_diag = off_diagonal(c).pow_(2).sum()
loss = on_diag + 0.0051 * off_diag
```

### On-Diagonal Term

```python
torch.diagonal(c).add_(-1).pow_(2).sum()
```

대각 성분 `c[i, i]`가 1에 가까워지도록 만든다.

```text
c[i, i] -> 1
```

이는 같은 feature dimension이 두 augmented view에서 일관되게 나타나도록 하는 **invariance term**이다.

### Off-Diagonal Term

```python
off_diagonal(c).pow_(2).sum()
```

비대각 성분 `c[i, j]`, `i != j`가 0에 가까워지도록 만든다.

```text
c[i, j] -> 0
```

이는 서로 다른 feature dimension들이 중복된 정보를 담지 않도록 하는 **redundancy reduction term**이다.

### Lambda

```python
loss = on_diag + 0.0051 * off_diag
```

`0.0051`은 off-diagonal term의 가중치이다. 논문에서는 보통 `lambda ≈ 5e-3`으로 설명된다.

---

## off_diagonal 함수

```python
def off_diagonal(x):
    n, m = x.shape
    assert n == m
    return x.flatten()[:-1].view(n - 1, n + 1)[:, 1:].flatten()
```

이 함수는 정사각행렬에서 대각 성분을 제외한 모든 값을 1차원 vector로 뽑는다.

예를 들어 `3 x 3` matrix라면 다음 값들만 가져온다.

```text
c01, c02,
c10, c12,
c20, c21
```

Barlow Twins loss에서 이 값들을 모두 0에 가깝게 만든다.

---

## Optimizer와 Learning Rate

현재 코드에서는 optimizer로 SGD를 사용한다.

```python
optimizer = torch.optim.SGD(
    optim_params,
    init_lr,
    momentum=args.momentum,
    weight_decay=args.weight_decay
)
```

learning rate는 cosine decay를 사용한다.

```python
cur_lr = init_lr * 0.5 * (1. + math.cos(math.pi * epoch / args.epochs))
```

논문 구현은 LARS optimizer, warm-up, cosine decay를 사용한다. 현재 코드는 학습 구조를 이해하기 위한 단순화된 버전으로 보는 것이 좋다.

---

## 구현 메모

### 1. 사용되지 않는 argument가 있다

다음 argument들은 Barlow Twins 코드에서는 실제로 거의 사용되지 않는다.

```python
--tau
--dim
--pred-dim
--fix-pred-lr
```

`tau`는 contrastive loss의 temperature에서 온 흔적이고, `pred-dim`, `fix-pred-lr`는 SimSiam/BYOL 계열 코드에서 온 흔적으로 보인다.

Barlow Twins에는 predictor가 없으므로 `pred-dim`은 필요하지 않다.

### 2. 논문과 코드의 optimizer가 다르다

논문은 LARS를 사용하지만, 현재 코드는 SGD를 사용한다. 따라서 논문 성능을 그대로 재현하는 코드라기보다 구조 학습용 코드로 이해하는 것이 안전하다.

### 3. checkpoint 저장 부분은 수정이 필요할 수 있다

현재 코드의 `save_model` 함수는 다음과 같다.

```python
torch.save(..., f=checkpoint+'/checkpoint.pth')
```

하지만 `checkpoint`는 `Path` 객체로 전달된다.

```python
parser.add_argument('--checkpoint', default='./checkpoint', type=Path)
```

`Path` 객체와 문자열을 `+`로 더하면 에러가 날 수 있다. 더 안전한 형태는 다음과 같다.

```python
torch.save(..., f=checkpoint / 'checkpoint.pth')
```

---

## Barlow Twins 코드 핵심 요약

Barlow Twins 구현에서 가장 중요한 부분은 다음 세 줄이다.

```python
c = self.bn(z1).T @ self.bn(z2)
c.div_(self.args.batch_size)
loss = on_diag + 0.0051 * off_diag
```

이 세 줄이 논문의 핵심을 그대로 구현한다.

```text
1. batch dimension 기준으로 embedding normalize
2. feature dimension 간 cross-correlation matrix 계산
3. diagonal은 1, off-diagonal은 0이 되도록 loss 계산
```

결국 구현 관점에서 Barlow Twins는 다음처럼 이해하면 된다.

> 두 augmented view의 embedding을 feature dimension 기준으로 비교해서, 같은 dimension은 일치시키고 다른 dimension은 decorrelation시키는 SSL 방법이다.

---

## 관련 개념
- [SSL Overview](/notes/machine-learning/ssl/ssl-overview/)
- [SimCLR](/notes/machine-learning/ssl/simclr/)
- [SimSiam](/notes/machine-learning/ssl/simsiam/)
