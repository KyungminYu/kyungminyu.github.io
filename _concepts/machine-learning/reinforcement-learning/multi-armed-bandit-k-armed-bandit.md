---
title: "Multi-Armed bandit - K-armed bandit"
permalink: /notes/machine-learning/reinforcement-learning/multi-armed-bandit-k-armed-bandit/
source_note: "Machine Learning/Reinforcement Learning/Multi-Armed bandit - K-armed bandit.md"
updated_at: "2026-11-28"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

## 정의

**K-Armed Bandit**은 실제 평균 보상을 모르는 $K$개의 arm(action) 중 하나를 반복해서 선택하면서, 가장 높은 평균 보상을 주는 arm을 찾는 문제이다.

각 round $t$에서 learner는 arm $i_t$를 하나 선택하고, **선택한 arm의 reward만** 관찰한다.

$$
i_t \text{ 선택} \rightarrow r_t \text{ 관찰}
$$

- 선택하지 않은 arm의 reward는 관찰할 수 없다.
- reward는 매번 달라질 수 있다.
- 각 arm에는 learner가 모르는 실제 평균 보상이 존재한다.

## 핵심 기호

### $\mu_i$: arm $i$의 실제 평균 보상

$$
\mu_i = \mathbb{E}[r \mid \text{arm } i \text{ 선택}]
$$

arm $i$를 반복해서 선택했을 때 얻는 reward의 실제 기댓값이다. learner는 $\mu_i$를 직접 알 수 없으므로 관찰한 reward의 표본 평균으로 추정한다.

$$
\hat{\mu}_i = \frac{1}{n_i}\sum_{j=1}^{n_i} r_{i,j}
$$

- $\mu_i$: 알 수 없는 실제 평균
- $\hat{\mu}_i$: 관찰한 reward로 계산한 추정 평균
- $n_i$: arm $i$를 선택한 횟수

### $\mu^*$: 최적 평균 보상

$$
\mu^* = \max_i \mu_i
$$

예를 들어 $\mu_1=3$, $\mu_2=7$, $\mu_3=5$이면 $\mu^*=7$이고 arm 2가 최적 arm이다.

### $\Delta_i$: arm $i$의 gap

$$
\Delta_i = \mu^* - \mu_i
$$

arm $i$가 최적 arm보다 평균적으로 얼마나 나쁜지를 나타낸다.

| arm | $\mu_i$ | $\Delta_i$ | 의미 |
|---:|---:|---:|---|
| 1 | 3 | 4 | 선택할 때 평균적으로 4만큼 손해 |
| 2 | 7 | 0 | 최적 arm이므로 손해 없음 |
| 3 | 5 | 2 | 선택할 때 평균적으로 2만큼 손해 |

따라서 $\Delta_i$는 arm $i$를 한 번 선택할 때 발생하는 **평균적인 기회비용**이다.

## Exploration과 Exploitation

learner가 $\mu_i$를 알고 있다면 최적 arm만 선택하면 된다. 하지만 실제 평균을 모르고 선택한 arm의 reward만 관찰할 수 있으므로 다음 두 가지를 함께 해야 한다.

- **Exploration:** 각 arm의 평균을 알아보기 위해 여러 arm을 시도한다.
- **Exploitation:** 현재까지 가장 좋다고 추정한 arm을 선택한다.

> [!summary] 한 줄 정리
> K-armed bandit은 실제 평균 $\mu_i$를 모르는 $K$개의 행동 중 하나를 반복해서 선택하면서, 탐색 비용을 줄이고 가장 높은 평균 보상 $\mu^*$를 가진 행동을 찾아가는 문제이다.