---
title: "Policy Gradient"
permalink: /notes/machine-learning/reinforcement-learning/policy-gradient/
source_note: "Machine Learning/Reinforcement Learning/Policy Gradient.md"
updated_at: "2026-12-02"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

- [Policy](/notes/machine-learning/reinforcement-learning/policy/) Gradient가 필요한 이유
  - 기존 value-based 방법은 각 행동의 가치 $Q(s,a)$를 학습한 후, 가장 가치가 높은 행동을 선택한다.
  - 하지만 행동의 가치를 각각 계산하는 대신, 상태 $s$에서 어떤 행동을 선택할지 나타내는 확률분포 $\pi_\theta(a\mid s)$를 직접 학습할 수도 있다.
  - 이것은 확률적인 행동 선택이 필요하거나 action space가 복잡할 때 유용하다.
  - 문제는 Policy에서 행동을 sampling하는 과정이 이산적이어서 reward로부터 직접 backpropagation할 수 없다는 것이다.
  - Policy Gradient는 sampled action 자체를 미분하지 않고, 그 행동을 선택한 로그확률을 미분하여 이 문제를 해결한다.

  $$\nabla_\theta J(\theta)
  =\mathbb E[r(s,a)\nabla_\theta\log\pi_\theta(a\mid s)]$$

  즉, 좋은 보상을 받은 행동의 선택 확률은 높이고, 나쁜 보상을 받은 행동의 선택 확률은 낮추도록 Policy를 직접 학습하는 방법이다.

- State마다 action value를 저장할 수 없는 이유
	- 기본 [Bandit](/notes/machine-learning/reinforcement-learning/bandit/)에서는 상태가 없다.
	- 그런데 상태가 생기면 표를 만들기 어렵다.
		  단순한 상태라면 만들 수는 있지만, 상태가 이미지나 문장이라면 사실상 상태가 무한히 많다. 따라서 모든 $(s, a)$ 조합의 값을 표로 저장할 수 없다.(image, text, prompt 등의 상태인 경우)
	- 이 경우, 신경망이 행동별 점수를 계산
		  Neural Network가 action score $f_\theta(s, a)$를 출력한다.
		  - s: 현재 상태
		  - a: 특정 행동
		  - $\theta$: 신경망 파라미터
		  - $f_\theta(s, a)$: 상태 s에서 행동 a가 얼마나 좋아보이는 지를 나타내는 점수
			
		그런데 점수 자체는 확률이 아니므로 [Softmax](/notes/machine-learning/core-concepts/softmax/)를 적용한다.
		$$\pi_\theta(a\vert s) = \frac{e^{f_\theta(s, a)}}{\sum_{a'} e^{f_\theta(s, a')}}$$
		여기서 $\pi_\theta(a\vert s)$는 상태 s에서 행동 a를 선택할 확률이다.
		이게 Policy이다.
	- Expected reward를 최대화
	  Policy의 목표는 좋은 행동 하나를 외우는 것이 아니라, 여러 상태에서 얻는 평균 보상을 최대화하는 것이다.
	  $$J(\theta)=\mathbb{E}_{s,\;a\sim\pi_\theta(\cdot\mid s)}[r(s,a)]$$
		-$J(\theta)$: 현재 Policy가 얻을 것으로 기대되는 평균 보상
		-$a\sim\pi_\theta(\cdot\mid s)$: 상태 $s$에서 Policy의 확률에 따라 행동 $a$를 sampling
		-$r(s,a)$: 상태 $s$에서 행동 $a$를 수행해 얻은 보상
		
		즉, 신경망 파라미터 $\theta$를 조절하여 높은 보상을 주는 행동을 더 자주 선택하게 만드는 것이 목표이다.
	- 직접 Backpropagation할 수 없는 이유
	  $$s \rightarrow \pi_\theta(a\mid s)
	\rightarrow \text{action sampling}
	\rightarrow r(s,a)$$
	
	신경망과 softmax는 미분할 수 있지만, 확률분포에서 이산적인 행동 하나를 뽑는 sampling은 미분할 수 없다.
	따라서 reward에서 시작하여 sampled action을 통과하는 방식으로는 $\theta$까지 직접 backpropagation할 수 없다.
- Score-function identity
	설명을 단순화하기 위해 상태 $s$를 고정하면 기대 보상은 다음과 같다.

	$$J(\theta)=\sum_a\pi_\theta(a)r(a)$$

	이를 $\theta$에 대해 미분하면

	$$\nabla_\theta J(\theta)
	=\sum_a r(a)\nabla_\theta\pi_\theta(a)$$

	다음 관계를 사용하면

	$$\nabla_\theta\pi_\theta(a)
	=\pi_\theta(a)\nabla_\theta\log\pi_\theta(a)$$

	기대 보상의 gradient를 다음과 같이 바꿀 수 있다.

	$$\nabla_\theta J(\theta)
	=\mathbb{E}_{a\sim\pi_\theta}
	[r(a)\nabla_\theta\log\pi_\theta(a)]$$

	이것이 Score-function identity이다.

	핵심은 sampled action 자체를 미분하는 것이 아니라, 그 행동을 선택한 로그확률 $\log\pi_\theta(a)$을 미분하는 것이다.
	로그확률은 신경망이 계산한 값이므로 일반적인 backpropagation을 사용할 수 있다.
		-> Reward Function 자체를 미분하지 않음
		-> 현재 Policy에서 action을 sample 하고 reward 숫자만 받으면 gradient의 unbiased estimate를 만들 수 있다.
		-> 미분하는 대상은 우리가 가진 model의 $\log \pi_\theta$뿐 이므로 ordinary backpropagation을 쓸 수 있다.
- Policy Gradient update의 의미
  현재 Policy에서 행동 $a$를 하나 뽑고 보상 $r(a)$를 받은 뒤, 다음 값을 gradient의 추정치로 사용한다.
  $$r(a)\nabla_\theta\log\pi_\theta(a)$$
	- 큰 양의 보상: 선택한 행동의 확률을 크게 높인다.
	- 음의 보상: 선택한 행동의 확률을 낮춘다.
	- 보상의 절댓값: update의 크기를 결정한다.
	따라서 Policy Gradient는 보상이 좋았던 행동을 앞으로 더 자주 선택하도록 Policy를 직접 학습한다.
- Softmax Policy에서 gradient의 의미
  logit을 $\theta$라고 단순화하면
  $$\nabla_\theta\log\pi_\theta(a)=e_a-\pi_\theta$$
  여기서 $e_a$는 선택된 행동의 위치만 1이고 나머지는 0인 one-hot vector이다.
  따라서 gradient는 선택된 행동의 확률은 높이고, 다른 행동들의 확률은 낮추는 방향으로 작동한다.
  여기에 reward를 곱하므로 reward가 그 변화의 방향과 크기를 결정한다.
