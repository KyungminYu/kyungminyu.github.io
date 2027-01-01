---
title: "Softmax"
permalink: /notes/machine-learning/core-concepts/softmax/
source_note: "Machine Learning/Core Concepts/Softmax.md"
updated_at: "2026-12-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

Softmax는 여러개의 점수를 합이 1인 확률 분포로 바꾸는 함수이다.

특징
- 모든 값이 0과 1 사이이다.
- 전체 합이 1이다.
- 원래 점수가 높을 수록 더 높은 확률을 가진다
- 점수차이를 지수 $e^z$가 강조한다.

[Policy Gradient](/notes/machine-learning/reinforcement-learning/policy-gradient/)에서는
$$\pi_\theta(a\mid s) = \frac{e^{f_\theta(s,a)}} {\sum_{a'}e^{f_\theta(s,a')}} $$

로 사용

- $f_\theta(s,a)$: 신경망이 계산한 행동 $a$의 점수
- 분자: 특정 행동의 점수를 양수로 변환
- 분모: 모든 행동의 값을 더해 전체 합을 1로 정규화
- $\pi_\theta(a\mid s)$: 상태 $s$에서 행동 $a$를 선택할 확률

한마디로:

> **Softmax는 신경망의 행동별 점수를 실제 행동 선택에 사용할 수 있는 확률로 바꿔줍니다.**