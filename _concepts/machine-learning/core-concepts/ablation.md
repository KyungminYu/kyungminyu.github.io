---
title: "Ablation"
permalink: /notes/machine-learning/core-concepts/ablation/
source_note: "Machine Learning/Core Concepts/Ablation.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Ablation (Ablation Study)


## Definition (English)

**Ablation (Ablation Study)** is an experimental method in machine learning and systems research where **individual components of a model (e.g., a module, loss term, data augmentation, or hyperparameter) are systematically removed or modified to measure their individual contribution to overall performance**.

- **Origin**: Borrowed from neuroscience/medicine, where removing part of a tissue or brain region reveals what function it serves.
- **Purpose**: Isolates **which parts actually matter** and verifies whether added architectural or algorithmic complexity is truly necessary.

---

## 예시 (Examples)

- **[SimSiam](/notes/machine-learning/ssl/simsiam/)**: `Stop-gradient` 또는 `Predictor`를 제거했을 때 representation collapse가 발생하는지 확인하여 두 요소의 필수성을 검증.
- **[Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)**: Loss에서 `off-diagonal term`을 제거했을 때 feature dimension 간 중복(redundancy)이 커지는지 확인.
- **[MoCo](/notes/machine-learning/ssl/moco/)**: Momentum 값($m = 0 \sim 0.999$)을 변화시키며 dictionary 일관성이 성능에 미치는 영향 측정.
