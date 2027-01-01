---
title: "Bandit"
permalink: /notes/machine-learning/reinforcement-learning/bandit/
source_note: "Machine Learning/Reinforcement Learning/Bandit.md"
updated_at: "2026-12-01"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

Bandit은 여러 행동중 하나를 골라 보상을 받는 가장 단순한 의사결정 문제를 말한다.

이름은 카지노의 슬롯머신(One-armed bandit)에서 왔다.

예를 들어 슬롯머신이 3개 있다고 해보먄

- A 머신: 평균적으로 보상이 작음
- B 머신: 평균적으로 보상이 큼
- C 머신: 아직 잘 모름

하지만 처음에는 각 머신의 보상 수준을 알 수 없습니다. 매번 하나를 선택하고, 그 머신에서 나온 보상만 관찰할 수 있습니다.

$$\text{행동 선택 }a \rightarrow \text{보상 }r(a)$$

목표는 여러번 선택하면서 누적 보상을 최대화하는 것

고려해야할 것은, Exploration(탐색)(잘 모르는 행동의 시도), Exploitation(활용)(지금까지 가장 좋았던 행동 선택)

일반적인 Bandit은 State가 없는 경우를 고려한다.
$$a \rightarrow r(a) $$

그래서 행동마다, 평균 보상만 저장하면 된다.
$$Q(A) = 0.3,  Q(B) = 0.7,  Q(C) = 0.4$$
반면, 사용자의 나이, 취향, 현재 화면 같은 상태가 추가되면 **Contextual Bandit**이 된다. 
$$s \rightarrow a \rightarrow r(s, a) $$
이 경우 사용자의 상태가 너무 다양해서 모든 $(s, a)$의 값을 표에 저장하기 어렵다. 그래서 신경망이 상태를 보고 행동의 점수나 확률을 걔산한다.

즉, 차이는
$$ \boxed{\text{Bandit: 행동을 고르고 즉시 보상을 받음}} $$$$ \boxed{\text{강화학습: 여러 상태와 행동을 거친 뒤 미래 보상까지 고려함}}$$
Bandit은 Reinforcement Learning을 이해하기 위한 단순한 출발점.