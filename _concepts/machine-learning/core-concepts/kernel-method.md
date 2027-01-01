---
title: "Kernel Method"
permalink: /notes/machine-learning/core-concepts/kernel-method/
source_note: "Machine Learning/Core Concepts/Kernel Method.md"
updated_at: "2026-12-30"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Kernel Method

## Kernel trick

Feature map을 명시적으로 만들지 않고 inner product를 계산한다.

$$k(x,x')=\phi(x)^\top\phi(x').$$

## Representer form

L2-regularized optimum은 training features의 span에 있으므로

$$w^*=\sum_i\alpha_i\phi(x_i),\qquad
f(x)=\sum_i\alpha_i k(x_i,x).$$

## 대표 kernel

- Linear: $x^\top x'$
- Polynomial: $(x^\top x'+c)^p$
- RBF: $\exp\left(-\|x-x'\|^2/(2\sigma^2)\right)$

## Tradeoff

- explicit high-dimensional feature 계산을 피함
- 계산이 feature dimension 대신 $n\times n$ kernel matrix에 의존
- $d'\gg n$이면 유리할 수 있으나 (n)이 크면 메모리/시간 병목

## 연결

[선형 모델](/notes/machine-learning/core-concepts/선형-모델/) · [Regularization](/notes/machine-learning/core-concepts/regularization/) · [Support Vector Machine](/notes/machine-learning/core-concepts/support-vector-machine/)
