---
title: "Regularization"
permalink: /concepts/regularization/
source_note: "Regularization.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# Regularization

Empirical risk에 model complexity penalty를 추가한다.

## L2 / Ridge

$$J(w)=\hat R(w)+\frac\lambda2\|w\|_2^2.$$

- weight를 전반적으로 shrink
- smooth/small-norm solution 선호
- feature를 정확히 0으로 만들지는 않는 편

## L1 / Lasso

$$J(w)=\hat R(w)+\lambda\|w\|_1.$$

- sparse solution 유도
- 일부 coefficient가 정확히 0
- 0에서 non-differentiable

## 명시적 vs 암묵적

- **Explicit regularization**: objective에 penalty가 직접 존재
- **Implicit regularization/bias**: optimizer와 initialization이 objective의 여러 해 중 특정 해를 선택

$\lambda$는 training loss만 보고 정하지 않고 validation set으로 선택한다.

## 연결

[Bias-Variance Tradeoff]({{ '/concepts/bias-variance-tradeoff/' | relative_url }}) · [Kernel Method]({{ '/concepts/kernel-method/' | relative_url }}) · [Support Vector Machine]({{ '/concepts/support-vector-machine/' | relative_url }})

## 근거

Lecture 3–5 자료, Assignment 2 Problems 2–3.

