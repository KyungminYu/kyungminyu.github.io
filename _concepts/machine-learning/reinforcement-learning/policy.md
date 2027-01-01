---
title: "Policy"
permalink: /notes/machine-learning/reinforcement-learning/policy/
source_note: "Machine Learning/Reinforcement Learning/Policy.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

**Policy(정책)는 강화학습에서

> **현재 상태 \(s\)를 보고 어떤 행동 \(a\)을 선택할지 정하는 규칙**


예를 들어 게임에서:

- 상태 \(s\): 적이 앞에 있음
- 가능한 행동 \(a\): 공격, 방어, 도망
- Policy: 각 행동을 선택할 확률

$$\pi_\theta(a\mid s)=P(a\mid s)$$

예를 들어 Policy가 다음과 같을 수 있습니다.

$$\pi_\theta(\cdot\mid s) = [\text{공격 }0.6,\ \text{방어 }0.3,\ \text{도망 }0.1]$$

그러면 현재 상태에서:

- 60% 확률로 공격
- 30% 확률로 방어
- 10% 확률로 도망

을 선택합니다.

여기서 $\theta$는 이 확률들을 결정하는 신경망의 파라미터입니다.

REINFORCE는 보상을 이용하여 이 Policy를 수정합니다.

- 공격해서 좋은 보상 → 다음에는 공격 확률 증가
- 공격해서 나쁜 보상 → 다음에는 공격 확률 감소

즉,

$$ \boxed{\text{Policy}=\text{상태를 입력받아 행동의 선택 확률을 출력하는 규칙}}$$



