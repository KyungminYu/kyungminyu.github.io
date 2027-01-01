---
title: "Regret"
permalink: /notes/machine-learning/reinforcement-learning/regret/
source_note: "Machine Learning/Reinforcement Learning/Regret.md"
updated_at: "2026-12-02"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

Regret은 지금까지 실제로 얻은 보상이 음수라는 뜻이 아니라, 처음부터 최적 arm만 선택했다면 얻었을 보상과 실제 선택으로 얻은 보상의 기대 차이를 의미한다.
  즉, 최적행동을 놓쳐서 발생한 기회바용을 의미
  $$R_t=\sum_{k=1}^{t}(\mu^*-\mu_{i_k})$$
	- $\mu^*$: 최적 arm의 평균 보상
	- $(\mu_{i_k})$$:k번째에 선택한 arm의 평균 보상
	- $\mu^*-\mu_{i_k}$: 그 선택으로 발생한 손해
	  
  또한, $$\mathbb E[R_t] =\sum_{i=1}^{K}\Delta_i\,\mathbb E[n_i(t)]$$
    즉, $$regret = arm이 나쁜 정도 x 선택 횟수$$
	- linear regret: regret이 t에 비례해 증가 -> 계속 일정 비율로 잘못 선택
	  매 round마다 일정 비율을 계속 낭비한다.
	- Sublinear regret: $R_t/t$ -> 0 -> 시간이 갈수록 잘못 선택하는 비율이 0에 가까워짐
	  평균 reward가 최적의 arm reward로 수렴한다
	  좋은 bandit 알고리즘의 목표는 sublinear regret이다.