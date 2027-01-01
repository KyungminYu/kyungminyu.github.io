---
title: "Pseudo-label"
permalink: /notes/machine-learning/core-concepts/pseudo-label/
source_note: "Machine Learning/Core Concepts/Pseudo-label.md"
updated_at: "2026-12-02"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

### Pseudo-label이라는 말의 의미

정답 행동을 알려주는 사람이 없으므로, 모델이 직접 뽑은 행동을 임시 정답인 **pseudo-label**처럼 사용합니다.

하지만 그 행동이 정말 좋은지는 reward로 판단합니다.

- 높은 reward → “이 행동은 좋은 정답이었다”
- 음의 reward → “이 행동은 나쁜 선택이었다”

즉, REINFORCE는 다음과 같은 방식입니다.

> **자신이 선택한 행동을 임시 정답으로 두고, 받은 보상으로 그 행동을 얼마나 강화하거나 약화할지 결정하는 학습 방법입니다.** 