---
title: "Gradient Descent와 SGD"
permalink: /notes/machine-learning/core-concepts/gradient-descent와-sgd/
source_note: "Machine Learning/Core Concepts/Gradient Descent와 SGD.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Gradient Descent와 SGD

## Gradient Descent

$$w_{t+1}=w_t-\eta\nabla\hat R(w_t).$$

$\eta$가 너무 크면 divergence, 너무 작으면 느린 convergence가 발생한다.

## SGD

무작위 표본 (i)의 gradient (g_i)로 update한다.

$$w_{t+1}=w_t-\eta g_i(w_t),\qquad
\mathbb E[g_i]=\nabla\hat R.$$

각 update는 noisy하지만 싸고, 기대값에서 full gradient와 일치한다.

## Mini-batch

Batch size $B$의 독립 gradient 평균은 한 표본 gradient보다 variance가 작다. 수업/Assignment 1의 조건에서는 $\operatorname{Var}(\bar g_B)=\sigma^2/B$이다.

## Implicit bias

Objective가 같은 해를 여러 개 허용해도 initialization과 update trajectory가 특정 해를 선택할 수 있다. 예: 0에서 시작한 overparameterized linear regression GD의 minimum-norm solution.

## 연결

[../../Math & Linear Algebra/Convexity](/notes/math-&-linear-algebra/convexity/) · [Empirical Risk Minimization](/notes/machine-learning/core-concepts/empirical-risk-minimization/) · [Regularization](/notes/machine-learning/core-concepts/regularization/)
