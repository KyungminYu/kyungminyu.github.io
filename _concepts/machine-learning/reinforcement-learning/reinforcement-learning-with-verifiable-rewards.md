---
title: "Reinforcement Learning with Verifiable Rewards"
permalink: /notes/machine-learning/reinforcement-learning/reinforcement-learning-with-verifiable-rewards/
source_note: "Machine Learning/Reinforcement Learning/Reinforcement Learning with Verifiable Rewards.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Reinforcement Learning"
---
<!-- Generated concept. Do not edit this copy. -->

RLVR(Reinforcement Learning with Verifiable Rewards)는 사람이나 reward model이 답변을 평가하는 대신, 규칙으로 답이 맞는지 자동 검사함

- 수학: 최종 답이 정답과 일치하는가?
- 코딩: 테스트를 통과하는가?
- 형식: 요구된 출력 형식을 지켰는가?

예를 들어:
$$r= \begin{cases} 1 & \text{정답}\\ 0 & \text{오답} \end{cases}$$

모델이 답변을 생성하면 checker가 0 또는 1을 주고, 정답을 만든 response의 확률을 높인다.

장점은 사람이 답변마다 점수를 줄 필요가 없다는 것(Model이 결정하니깐)