---
title: "XAI Overview"
permalink: /notes/machine-learning/xai/xai-overview/
source_note: "Machine Learning/XAI/XAI Overview.md"
updated_at: "2027-01-01"
folder: "Machine Learning/XAI"
---
<!-- Generated concept. Do not edit this copy. -->

# XAI (Explainable AI)

XAI(Explainable [AI](/notes/machine-learning/core-concepts/인공지능이란/))는 딥러닝 모델의 예측 결과를 사람이 이해할 수 있는 형태로 설명하고, 판단 근거를 분석하기 위한 방법론이다.

딥러닝 모델은 높은 정확도를 내더라도, 그 결과가 **어떤 근거와 내부 계산 과정에서 나온 것인지** 알기 어렵다(Black Box 문제). 이를 분석하지 못하면 모델이 맞았을 때도 신뢰하기 어렵고, 틀렸을 때도 무엇을 수정해야 하는지 판단하기 어렵다.

---

## 필요성

1. **신뢰도 및 안정성 검증**
   - 의료, 자율주행, 금융처럼 실패 비용이 큰 분야에서는 단순 정확도뿐 아니라 판단 근거의 타당성이 중요하다.
   - 예: Chest X-Ray 분류 모델이 실제 병변이 아니라 환자 몸에 삽입된 관(tube)을 보고 높은 정확도를 내는 경우처럼, 데이터셋 편향이나 우연한 배경 단서(shortcut)에 의존하는 문제를 탐지해야 한다.
2. **블랙박스(Black Box) 분석 및 디버깅**
   - 모델이 정답을 맞혔을 때 **왜 맞혔는지**, 틀렸을 때 **왜 틀렸는지** 파악해 모델 구조나 데이터를 개선할 수 있다.

---

## 접근 방식 비교

| 접근법 | 핵심 아이디어 | 대표 예시 |
|---|---|---|
| **Forward-based method** | 입력을 변형해 보며 출력이 어떻게 변하는지 관찰 | Occlusion, Perturbation |
| **Backward-based method** | 출력에서 입력/feature 방향으로 gradient나 activation을 역추적 | Saliency Map, CAM, Grad-CAM |

---

## Forward-Based Method (Occlusion)

모델 내부를 직접 열지 않고, **입력 이미지의 일부 영역을 가렸을 때(occlusion) 출력 확률이 어떻게 변하는지** 관찰하는 방식이다.

### 동작 원리 및 예시

1. 원본 이미지를 모델에 입력해 기준 예측 점수를 확인한다. (예: 개·고양이가 함께 있는 이미지에서 `Dog: 2.3`, `Cat: 1.9`)
2. 이미지의 특정 영역을 회색 패치 등으로 가린 뒤 다시 forward propagation을 수행한다.
   - 개 얼굴 영역을 가리면 `Dog: 0.8`로 급락하고 `Cat: 1.9`는 유지된다.
   - 고양이 영역을 가리면 `Dog: 2.3`은 유지되고 `Cat: 0.7`로 급락한다.
3. 패치를 슬라이딩하며 점수 하락 폭을 기록해 **Occlusion Map**으로 시각화하면, 모델이 각 클래스를 판단할 때 중요하게 본 영역을 확인할 수 있다.

### 장단점

- **장점**
  - 직관적이다 (Intuitive).
  - 구현이 단순하다 (Simple to implement) — 모델 내부 구조를 몰라도 적용 가능.
- **단점**
  - 영역을 어떻게 분할/마스킹할지(how to segment: 사각형, 원형, 세그먼트 등)에 따라 결과가 달라진다.
  - 여러 영역을 반복적으로 가리며 forward pass를 수행해야 하므로 계산 시간(long implementation/inference time)이 길다.
  - 모델 내부의 gradient나 feature 표현을 직접 설명하지는 못한다.

---

## 관련 개념

- [CAM](/notes/machine-learning/xai/cam/)
- [Grad-CAM](/notes/machine-learning/xai/grad-cam/)
