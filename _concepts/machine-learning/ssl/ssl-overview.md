---
title: "SSL Overview"
permalink: /notes/machine-learning/ssl/ssl-overview/
source_note: "Machine Learning/SSL/SSL Overview.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# SSL (Self-Supervised Learning) Overview

Self-Supervised Learning(SSL)은 사람이 직접 단 라벨(label) 없이, **데이터 자체의 구조와 내재된 정보**를 이용해 유용한 표현(representation)을 학습하는 방법론이다.

---

## 왜 SSL이 필요한가?

1. **대규모 라벨링의 한계**
   - 자율주행(예: 테슬라) 등 현실의 방대한 데이터에 모두 수작업 라벨을 붙이는 것은 불가능하다.
2. **데이터 내 정보의 최대 활용 (Yann LeCun의 케이크 비유)**
   - 라벨 정보는 전체 케이크(데이터 내 정보) 위의 작은 체리에 불과하다. SSL은 이미지 안에 담긴 풍부한 정보를 최대한 학습한다.
   - 의료 도메인(예: Google MICLe)처럼 라벨링 비용이 큰 분야에서도 SSL pre-training 후 fine-tuning이 순수 지도학습보다 높은 성능을 보인다.

### 학습 방식별 활용 정보량

$$
\text{Pure RL} \;\longrightarrow\; \text{Supervised Learning} \;\longrightarrow\; \text{Self-Supervised Learning}
$$

| 방법론 | 출력/활용 정보량 | 예시 |
|---|---|---|
| 강화학습 (RL) | 간단한 스칼라 보상 | 알파고의 승/패 |
| 지도학습 (SL) | 카테고리, 제한된 라벨 수 | 분류 클래스 개수만큼만 학습 |
| 자기지도학습 (SSL) | 데이터 내 최대한의 정보 | 지정한 embedding dimension만큼 학습 |

---

## Classic SSL 접근법과 한계

### 1. Generative 방식 (Image as Label)
- **Auto Encoder**: 입력을 저차원 latent로 압축한 뒤 원본을 복원하며 핵심 정보 학습.
- **Context Encoder**: 이미지 일부를 마스킹(masking)하고 주변 맥락으로부터 가려진 영역을 복원.
- **한계**: 표현 학습만 필요할 때도 학습 시 디코더(decoder)가 반드시 필요해 연산 비용이 크다.

### 2. Proxy Task 방식 (Pseudo Label 생성)
디코더 없이 가짜(proxy) 태스크와 자동 생성된 pseudo label로 학습한다.
- **Exampler**: 각 이미지를 고유 클래스로 간주 (예: ImageNet 100만 장 → 100만 클래스).
- **Relative Patch Location**: 이미지를 9개 패치로 나누고, 중앙 패치 대비 다른 패치의 상대 위치 예측.
- **Rotation**: 0°, 90°, 180°, 270° 회전 각도 분류.
- **Jigsaw Puzzle**: 섞인 9개 패치의 원래 순열(보통 대표 100개 순열) 맞추기.
- **한계**: 휴리스틱 설계가 많이 들어가며, proxy task 성능과 고차원 semantic representation 사이의 관계가 불명확하다.

---

## Contrastive Learning 및 현대 SSL의 흐름

Classic SSL의 한계를 극복하기 위해, 유사한 샘플(positive pair)은 임베딩 공간에서 **가깝게**, 상이한 샘플(negative pair)은 **멀게** 배치하는 **Contrastive Learning**과 이를 확장한 **Non-contrastive SSL**이 발전했다.

- **Contrastive**: [SimCLR](/notes/machine-learning/ssl/simclr/), [MoCo](/notes/machine-learning/ssl/moco/)
- **Non-contrastive (Asymmetric)**: [BYOL](/notes/machine-learning/ssl/byol/), [SimSiam](/notes/machine-learning/ssl/simsiam/)
- **Redundancy Reduction**: [Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)
