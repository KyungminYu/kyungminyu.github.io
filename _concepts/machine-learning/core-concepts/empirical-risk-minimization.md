---
title: "Empirical Risk Minimization"
permalink: /notes/machine-learning/core-concepts/empirical-risk-minimization/
source_note: "Machine Learning/Core Concepts/Empirical Risk Minimization.md"
updated_at: "2026-12-30"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Empirical Risk Minimization

Training sample에서 평균 loss가 가장 작은 parameter를 선택한다.

$$\hat R(w)=\frac1n\sum_{i=1}^n\ell(f_w(x_i),y_i),\qquad
w^*=\arg\min_w\hat R(w).$$

## 해석

ERM은 학습 문제를 **model family + loss + optimization**으로 분해한다.

- model family가 너무 제한되면 high bias
- 너무 유연하면 empirical risk는 낮아져도 high variance 가능
- optimization이 실패하면 ERM optimum에 도달하지 못함
- regularization을 더하면 empirical risk만이 아니라 complexity도 함께 최소화

## 연결

[선형 모델](/notes/machine-learning/core-concepts/선형-모델/) · [Gradient Descent와 SGD](/notes/machine-learning/core-concepts/gradient-descent와-sgd/) · [Regularization](/notes/machine-learning/core-concepts/regularization/) · [일반화와 모델 평가](/notes/machine-learning/core-concepts/일반화와-모델-평가/)

