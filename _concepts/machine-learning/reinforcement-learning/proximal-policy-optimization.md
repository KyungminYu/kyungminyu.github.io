---
title: "Proximal Policy Optimization"
permalink: /notes/machine-learning/reinforcement-learning/proximal-policy-optimization/
source_note: "Machine Learning/Reinforcement Learning/Proximal Policy Optimization.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

PPO(Proximal Policy Optimization)는 기존 [Policy](/notes/machine-learning/reinforcement-learning/policy/)에서 너무 멀리 벗어나지 않도록 제한하면서, 같은 Sample batch로 policy를 여러번 업데이트 하는 방법

Why is this concept required?
: REINFORCE에서는 현재 Policy로 데이터를 수집한다.
$$\pi_{old} \rightarrow sample\space batch$$
그 데이터로 한번 업데이트 하면 policy가 $\pi_\theta$로 바뀐다. 그러면 sample은 $\pi_{old}$가 만든 것이므로 현재 policy의 분포와 맞지 않아진다.(Policy가 바뀐다는것은 행동을 선택하는 확률 분포가 바뀐다는것)

PPO는 두 policy가 행동 a에 주는 확률의 비율을 계산한다.
$$ \rho(\theta) = \frac{\pi_\theta(a\mid s)} {\pi_{\text{old}}(a\mid s)}$$

예를 들어 old policy에서 행동 확률이 0.5, new policy에서는 0.6이면
$$ \rho=\frac{0.6}{0.5}=1.2 $$

이다. 즉, 그 행동의 확률이 이전보다 20% 증가했다는 뜻

- $\rho=1$: 확률 변화 없음
- $\rho>1$: 해당 행동의 확률 증가
- $\rho<1$: 해당 행동의 확률 감소


왜 Clipling 하는가? 
PPO Cliping은 exact constraint가 아니라 큰 update의 incentive를 제거하는 실용적 장치

한 batch로 여러번 학습하면 좋은 행동의 확률을 지나치게 높이거나, 나쁜 행동의 확률을 지나치게 낮출 수 있다. 

그래서 $\epsilon_{\text{clip}}=0.2$라면 ratio를 대략 $$[0.8,1.2]$$범위에서 관리.
- 좋은 행동 \(A>0\): 확률을 높이되 20%보다 더 높이는 것을 추가로 보상하지 않음
- 나쁜 행동 \(A<0\): 확률을 낮추되 20%보다 더 낮추는 것을 추가로 보상하지 않음
여기서 $A$는 advantage로, 그 행동이 기대보다 얼마나 좋거나 나빴는지를 의미합니다.

중요한 점은 clipping이 확률을 강제로 이 범위에 고정하는 것은 아니라는 것입니다. 범위를 넘는 변화에 대한 추가 이득을 없애서, 너무 큰 업데이트를 할 이유를 줄이는 방식입니다.

한 줄 요약:
$$\boxed{\text{PPO = 같은 데이터를 재사용하되 policy가 한꺼번에 너무 많이 변하지 않게 하는 방법}}$$


PPO에서 $\epsilon_{\text{clip}}$는 기존 Policy에 비해 행동 확률이 어느정도까지 변한는것을 보상할지 정하는 범위
$$ \rho(\theta) = \frac{\pi_\theta(a\mid s)} {\pi_{\text{old}}(a\mid s)}$$

클리핑 범위는 다음과 같습니다.

$$ [1-\epsilon_{\text{clip}},\;1+\epsilon_{\text{clip}}]$$

예를 들어

$$ \epsilon_{\text{clip}}=0.2$$

이면

$$[0.8,\;1.2]$$

가 됩니다. 이는 old policy와 비교하여 선택한 행동의 확률을 대략 **20% 낮추거나 높이는 범위까지** objective에서 보상하겠다는 뜻입니다.

예를 들어 기존 행동 확률이 0.5라면:
$$0.5\times0.8=0.4,\qquad 0.5\times1.2=0.6 $$

즉, 새로운 확률이 약 $0.4\sim0.6$ 범위를 넘어 더 변해도 추가적인 학습 이득을 주지 않습니다.

- 작은 $\epsilon_{\text{clip}}$: policy를 조심스럽게 조금씩 변경 → 안정적이지만 학습이 느릴 수 있음
- 큰 $\epsilon_{\text{clip}}$: 더 큰 변화를 허용 → 빠를 수 있지만 불안정할 수 있음

주의할 점은 $\epsilon_{\text{clip}}$이 **확률 자체의 변화량**이 아니라 **old probability에 대한 비율의 허용 폭**이라는 것입니다.

$$ \boxed{\epsilon_{\text{clip}} =\text{PPO가 한 batch에서 허용·보상하는 policy 변화의 상대적 범위}}$$