---
title: "Ablation"
permalink: /notes/machine-learning/core-concepts/ablation/
source_note: "Machine Learning/Core Concepts/Ablation.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# **Conversation Log**

PDF 지운건 넘어간다

알겠습니다. 양해해 주셔서 감사합니다.

현재 `10. 수업 정리`와 `20. Notes` 모두 정리 및 링크 검증까지 완료된 상태입니다. 추가로 정리하거나 수정할 부분이 있으면 말씀해 주세요.

SSL, XAI는 현재 내용을 유지하되 이미지 리소스는 제거하면서 이미지 안의 텍스트를 노트에 정리해서 집어넣고, 강의요약 형태를 개념 정리 형태로 바꿔줘,

SSL과 XAI의 강의 요약 형태(`CH01-*`, `CH02-*`, `(1)/(2)` 분할 등)를 개념 중심 노트로 통합·재구성하고, 모든 이미지 리소스(`resources/` 내 `.png` 24개)를 제거하면서 이미지 안의 수식·다이어그램·실험 표 텍스트를 각 노트에 반영했습니다.

### **최종 구조**

#### **20. Notes/Machine Learning/SSL**

- SSL Overview.md: SSL 필요성, Classic SSL(Generative / Proxy Task), Contrastive·Non-contrastive 흐름 정리
- SimCLR.md: 개념·기여·InfoNCE·Augmentation·구현 코드 + 이미지 속 `2N × 2N` positive pair 매칭 구조 반영
- MoCo.md: Queue·Momentum Encoder·Shuffling BN·구현 코드 + 이미지 속 InfoNCE 수식 및 End-to-end / Memory Bank / MoCo 비교 반영
- BYOL.md: Online/Target·Predictor·Normalized L2·구현 코드 + 이미지 속 아키텍처 차원(`GAP 2048 → FC 4096 → BN → ReLU → FC 256`) 및 LARS·τ\tauτ·배치 설정 반영
- SimSiam.md: Stop-gradient·Predictor·Ablation·구현 코드 + 이미지 속 Prediction MLP 정확도 표(`67.7% / 0.1% / 1.5% / 68.1%`) 및 EM 교대 최적화 수식 반영
- Barlow Twins.md: Redundancy Reduction·Ablation·구현 코드 + 이미지 속 Cross-Correlation 행렬/Loss 수식 및 세부 하이퍼파라미터 반영
- `code/`: `train_moco.py`, `train_byol.py`, `train_simsiam.py`, `train_barlowtwins.py`

#### **20. Notes/Machine Learning/XAI**

- XAI Overview.md: XAI 필요성, Forward-based(Occlusion) 원리 및 이미지 속 점수 변화 예시(`Dog 2.3 → 0.8`, `Cat 1.9 → 0.7`)·장단점 반영
- CAM.md: Saliency Map, Class Model Visualization, CAM 수식(ScS_cSc​, Mc(x,y)M_c(x, y)Mc​(x,y)) 및 장단점 반영
- Grad-CAM.md: 강의 감상문을 개념 정리 형식으로 전환하고, αkc\alpha_k^cαkc​·LGrad-CAMcL_{\text{Grad-CAM}}^cLGrad-CAMc​ 수식 및 다중 클래스/편향/Counterfactual 분석 정리

### **검증 결과**

- `SSL/resources/` 및 `XAI/resources/` 삭제 완료(`.png` 참조 **0건**)
- 상대 경로 위키링크 **6건 정상 / 깨진 링크 0건** 확인

Ablation 이 어떤 개념인가, 한국어로, 영어로 설명해줘

### **한국어 설명 (Korean)**

**Ablation(어블레이션, 절제 실험 / Ablation Study)** 은 머신러닝·딥러닝 모델이나 시스템에서 **특정 구성 요소(모듈, 손실 함수 항, 데이터 증강, 하이퍼파라미터 등)를 하나씩 제거하거나 단순화했을 때 성능이 어떻게 변하는지 측정하는 실험 기법**입니다.

- **어원**: 의학/신경과학에서 특정 뇌 부위나 조직을 제거(ablation)해 그 부위의 기능을 파악하던 것에서 유래했습니다.
- **목적**: 전체 모델의 성능이 좋더라도 **"대체 어떤 요소가 실제로 성능 향상에 기여했는가?"**를 검증하기 위함입니다.
- **예시**:
    - **SimSiam**: `Stop-gradient`나 `Predictor`를 제거했을 때 representation collapse가 일어나는지 확인하여 각 요소의 필수성을 증명
    - **Barlow Twins**: Loss에서 `off-diagonal term`을 제거했을 때 feature 간 중복(redundancy)이 커지는지 확인

---

### **English Explanation**

**Ablation (Ablation Study)** is an experimental method in machine learning and systems research where **individual components of a model (such as a module, loss term, data augmentation, or hyperparameter) are systematically removed or modified to measure their individual contribution to overall performance**.

- **Origin**: Borrowed from neuroscience/medicine, where removing a part of tissue or brain region reveals what function that part serves.
- **Purpose**: Even if a full model achieves strong results, an ablation study isolates **which parts actually matter** and whether added complexity is truly justified.
- **Example**:
    - In **SimSiam**, removing `stop-gradient` or the `predictor` causes representation collapse, proving that both are essential.
    - In **Barlow Twins**, removing the `off-diagonal` loss term tests whether redundancy reduction is necessary to prevent collapsed representations.

_(참고: 현재 볼트 내 Ablation.md 파일이 비어 있는데, 원하시면 이 내용을 해당 노트에 정리해 드릴 수 있습니다.)_

정리해줘

Ablation.md에 한국어·영어 개념 설명과 `[SimSiam](/notes/machine-learning/ssl/simsiam/)`, `[Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)`, `[MoCo](/notes/machine-learning/ssl/moco/)` 예시를 포함해 정리했습니다.

영어로만

Ablation.md를 영어 버전으로만 정리했습니다.

```
# Ablation (Ablation Study)
```

```
**Ablation (Ablation Study)** is an experimental method in machine learning and systems research where **individual components of a model or system (e.g., a module, loss term, data augmentation, or hyperparameter) are systematically removed or modified to measure their individual contribution to overall performance**.
```

```
- **Origin**: Borrowed from neuroscience and medicine, where removing part of a tissue or brain region reveals what function that part serves.
```

```
- **Purpose**: Even when a full model performs well, an ablation study isolates **which components actually matter** and verifies whether added architectural or algorithmic complexity is justified.
```

```
---
```

```
## Examples
```

```
- **[SimSiam](/notes/machine-learning/ssl/simsiam/)**: Removing `stop-gradient` or the `predictor` causes representation collapse, demonstrating that both components are essential.
```

```
- **[Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)**: Removing the `off-diagonal` loss term tests whether redundancy reduction is necessary to prevent collapsed representations.
```

```
- **[MoCo](/notes/machine-learning/ssl/moco/)**: Varying the momentum coefficient ($m \in [0, 0.999]$) measures how dictionary consistency affects downstream performance.
```

![](/symbols-icons/icons/files/markdown.svg)
Ablation.md
20. Notes/Machine Learning/Core Concepts