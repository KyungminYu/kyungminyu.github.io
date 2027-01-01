---
title: "내적 Norm 거리"
permalink: /notes/machine-learning/math-&-linear-algebra/내적-norm-거리/
source_note: "Machine Learning/Math & Linear Algebra/내적 Norm 거리.md"
updated_at: "2026-10-02"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# 내적, Norm, 거리

## Inner product

$$x^\top y=\sum_jx_jy_j=\|x\|\|y\|\cos\theta.$$

- 양수: acute direction
- 0: orthogonal
- 음수: opposite direction 성분

## 주요 norm

$$\|x\|_1=\sum_j|x_j|,\qquad
\|x\|_2=\sqrt{\sum_jx_j^2},\qquad
\|x\|_\infty=\max_j|x_j|.$$

## Cauchy–Schwarz

$$|x^\top y|\le\|x\|_2\|y\|_2.$$

Perceptron mistake bound와 parameter perturbation 해석에 사용된다.

## Triangle inequality

$$\|x+y\|\le\|x\|+\|y\|.$$

## Hyperplane distance

Hyperplane $w^\top x+b=0$에서 point (x_0)까지 signed distance는

$$\frac{w^\top x_0+b}{\|w\|_2}.$$

Label $y\in\{-1,+1\}$을 곱하면 SVM geometric margin이다.

## Regularization geometry

- L2 ball: 원/구, smooth boundary
- L1 ball: diamond/cross-polytope, axis 위 corner

L1 corner가 sparse solution을 유도하는 시각적 이유다.

## 시험 함정

Functional margin $y(w^\top x+b)$은 $(w,b)$ scale에 따라 변하지만 geometric margin은 $\|w\|$로 나누므로 scale invariant다.
