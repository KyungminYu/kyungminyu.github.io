---
title: "Grad-CAM"
permalink: /notes/machine-learning/xai/grad-cam/
source_note: "Machine Learning/XAI/Grad-CAM.md"
updated_at: "2027-01-01"
folder: "Machine Learning/XAI"
---
<!-- Generated concept. Do not edit this copy. -->

# Grad-CAM (Gradient-weighted Class Activation Mapping)

Grad-CAM은 [CAM](/notes/machine-learning/xai/cam/)이 요구하던 **GAP(Global Average Pooling) 아키텍처 제약을 gradient로 해결**하여, 임의의 CNN 기반 모델에 범용적으로 적용할 수 있게 확장한 시각화 기법이다.

---

## CAM과의 핵심 차이

- **CAM**: `feature map`들을 **classifier weight** $W_k^c$로 가중합 (모델 내부에 GAP layer 필수)
- **Grad-CAM**: `feature map`들을 **gradient를 공간 평균낸 가중치** $\alpha_k^c$로 가중합 (GAP 없이 Flatten/FC 등 임의의 task-specific network에도 적용 가능)

> 주의: Grad-CAM 수식에서도 gradient를 평균낼 때 Global Average Pooling 연산을 수행하지만, 이는 **중요도 가중치를 계산하기 위한 연산**이지 모델 아키텍처 안에 GAP layer를 넣는다는 뜻이 아니다.

---

## 동작 흐름 및 수식

1. 이미지를 ConvNet에 통과시켜 마지막 convolution feature map $A^k$를 얻고, 임의의 후속 네트워크를 거쳐 클래스 score $y^c$를 계산한다.
2. Target class score $y^c$를 feature map $A^k$에 대해 역전파하여 gradient $\frac{\partial y^c}{\partial A_{xy}^k}$를 구한다.
3. 각 채널 $k$의 gradient map을 공간 방향($x, y$)으로 평균내어 채널 중요도 가중치 $\alpha_k^c$를 계산한다.

$$
\alpha_k^c = \frac{1}{Z} \sum_x \sum_y \frac{\partial y^c}{\partial A_{xy}^k}
$$

4. Feature map과 가중치 $\alpha_k^c$를 선형 결합한 뒤 **ReLU**를 적용해, 해당 클래스에 긍정적으로 기여한 영역만 남긴다.

$$
L_{\text{Grad-CAM}}^c = \text{ReLU}\left( \sum_k \alpha_k^c A^k \right)
$$

---

## CAM vs Grad-CAM 비교

| 구분 | CAM | Grad-CAM |
|---|---|---|
| 가중치 계산 방식 | Classifier weight 사용 | Backpropagation gradient의 공간 평균 사용 |
| GAP layer 필요 여부 | 모델 구조 내 GAP 필수 | 불필요 (다양한 CNN 구조에 적용 가능) |
| 장점 | 구조가 맞으면 매우 직관적 | 기존 학습된 모델 수정 없이 범용 적용 가능 |
| 공통점 | Feature map 가중합으로 heatmap 생성 | Feature map 가중합으로 heatmap 생성 |

---

## 주요 활용 및 실험적 인사이트

1. **Class-discriminative Localization**
   - 같은 이미지에 여러 객체가 있어도(`cat` / `dog`, `boat` / `person`, `person` / `train`), target class에 따라 해당 객체 영역만 선택적으로 강조한다.
2. **모델 진단 및 디버깅 (Diagnosing CNNs)**
   - 모델이 정답을 맞혔을 때 실제 객체를 근거로 맞혔는지, 오답일 때 어떤 혼동 근거가 있었는지 확인한다.
3. **데이터 편향(Bias) 탐지**
   - 예: 의사=남성, 간호사=여성으로 편향된 데이터에서 학습한 모델이 직업 특징이 아니라 얼굴/성별 단서에 집중하는지 탐지할 수 있다.
4. **Counterfactual Explanation**
   - 특정 클래스가 *아니라고* 판단하게 만드는 근거(음의 gradient 기여 영역)를 시각화해 모델이 배경이 아닌 전경 객체를 보고 판단하는지 검증한다.
5. **Layer 깊이에 따른 해석 차이**
   - **Shallow layer**: edge, texture, 색상 등 저수준 세부 특징 강조
   - **Deep layer**: 객체의 형태, 부분, 클래스와 직접 관련된 고수준 semantic 영역 강조

---

## 관련 개념

- [XAI Overview](/notes/machine-learning/xai/xai-overview/)
- [CAM](/notes/machine-learning/xai/cam/)
