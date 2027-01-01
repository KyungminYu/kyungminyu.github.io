---
title: "Support Vector Machine"
permalink: /notes/machine-learning/core-concepts/support-vector-machine/
source_note: "Machine Learning/Core Concepts/Support Vector Machine.md"
updated_at: "2026-12-30"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

## Hard margin

$$\min_{w,b}\frac12\|w\|_2^2
\quad\text{s.t.}\quad y_i\left(w^\top x_i+b\right)\ge1.$$

이는 geometric margin $1/\|w\|$을 최대화한다. 등호 제약을 만족하는 점이 support vector다.

## Soft margin

$$\min_{w,b,\xi}\frac12\|w\|_2^2+C\sum_i\xi_i,
\quad y_if(x_i)\ge1-\xi_i,
\quad\xi_i\ge0.$$

동등한 unconstrained 관점은 hinge loss + L2 regularization이다.

$$\frac1n\sum_i\max(0,1-y_if(x_i))+\frac\lambda2\|w\|_2^2.$$

## Kernel SVM

Dual representation에서 prediction은 support vectors와 kernel evaluations의 합으로 표현된다. 따라서 feature space에서 linear SVM을 학습하면서 입력 공간에서는 nonlinear boundary를 얻을 수 있다.

## Soft-margin dual

$$
\max_{\substack{0\le\alpha_i\le1\\y^\top\alpha=0}}
\frac1n\mathbf{1}^\top\alpha
-\frac1{2\lambda n^2}\alpha^\top YKY\alpha.
$$

여기서 $Y=\operatorname{diag}(y)$, $K_{ij}=\kappa(x_i,x_j)$다.

- Box constraint: hinge max identity에서 발생.
- Equality constraint: bias에 대한 stationarity에서 발생.
- $\alpha_i>0$인 support vector만 prediction에 기여.

$$
f(x)=\frac1{\lambda n}\sum_i\alpha_i y_i\kappa(x_i,x)+b.
$$

## Margin과 dual weight

| $m_i=y_if(x_i)$ | $\alpha_i$ |
|---|---|
| $m_i>1$ | $0$ |
| $m_i=1$ | $[0,1]$ 가능 |
| $m_i<1$ | $1$ |

## Dual 최적화

Feasible set은 box와 hyperplane의 교집합이다. Gradient ascent 뒤 이 집합으로 projection한다. 단순 clipping은 equality constraint를 보존하지 않는다.

## 연결

[손실 함수와 마진](/notes/machine-learning/core-concepts/손실-함수와-마진/) · [Kernel Method](/notes/machine-learning/core-concepts/kernel-method/) · [Regularization](/notes/machine-learning/core-concepts/regularization/) · [Constrained Optimization과 Projected Gradient Descent](/notes/machine-learning/core-concepts/constrained-optimization과-projected-gradient-descent/)
