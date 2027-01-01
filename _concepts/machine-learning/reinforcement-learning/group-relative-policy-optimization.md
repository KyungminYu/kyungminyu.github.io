---
title: "Group Relative Policy Optimization"
permalink: /notes/machine-learning/reinforcement-learning/group-relative-policy-optimization/
source_note: "Machine Learning/Reinforcement Learning/Group Relative Policy Optimization.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

GRPO(Group Relative Policy Optimization)는 같은 Prompt에 답변을 여러개 생성한 뒤 그 답변을 비교해서 어떤 답변의 확률을 높일지 정하는 강화학습 방법

##### 동작 과정

하나의 prompt x에 대해 G개의 답변을 생성
$$y_1,y_2,\ldots,y_G\sim\pi_\theta(\cdot\mid x)$$

각 답변의 reward를 계산
$$r_1,r_2,\ldots,r_G$$
그리고 그룹 평균과 비교하여 advantage를 계산
$$\hat A_i = \frac{r_i-\operatorname{mean}(r_1,\ldots,r_G)} {\operatorname{std}(r_1,\ldots,r_G)}$$
	여기서 왜 평균을 빼고 표준 편차로 나누는가?
	: 평균을 빼면 절대적인 reward가 아니라 그룹내 상대적 성과가 남는다.
	표준 편차로 나누면 문제마다 reward의 범위가 달라도 update 크기를 비슷하게 조정할 수 있음
	
	즉, 
	- 평균: 비교 기준인 baseline
	- 표준편차: update크기를 정규화
	- 결과: group-relative advantage

예를 들어 네 답변의 reward가
$$[1,0,0,1]$$
이라면 평균은 0.5이므로 advantage는 대략
$$[+1,-1,-1,+1]$$

- 평균보다 좋은 답변: $\hat A_i>0$ → 생성 확률 증가
- 평균보다 나쁜 답변: $\hat A_i<0$ → 생성 확률 감소

##### 왜 사용하는가?

일반적인 PPO는 답변이 기대보다 얼마나 좋은지를 판단하기 위해 별도의 **value model(critic)**을 학습할 수 있습니다.

GRPO는 별도의 value model 대신, **같은 prompt에서 생성한 답변들의 평균 reward를 baseline으로 사용**합니다.
$$\boxed{\text{GRPO}=\text{같은 prompt의 답변들을 서로 비교하여 학습}}$$

장점:
- 별도의 value model이 필요 없어 메모리와 계산량을 줄일 수 있음
- 절대적인 reward보다 같은 문제에서 답변 간 상대적 차이에 집중

한계:
- 모든 답변이 동일한 reward를 받으면 비교할 차이가 없어 학습 신호가 거의 없음
- 한 prompt당 여러 답변을 생성해야 하므로 sampling 비용이 큼

PPO와의 관계는 다음과 같습니다.
> **GRPO는 PPO의 업데이트 방식을 사용하되, advantage를 별도의 critic 대신 답변 그룹의 상대적인 reward로 계산하는 방법입니다.**