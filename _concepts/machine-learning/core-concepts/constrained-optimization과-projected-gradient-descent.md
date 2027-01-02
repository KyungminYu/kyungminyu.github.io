---
title: "Constrained Optimization과 Projected Gradient Descent"
permalink: /notes/machine-learning/core-concepts/constrained-optimization과-projected-gradient-descent/
source_note: "Machine Learning/Core Concepts/Constrained Optimization과 Projected Gradient Descent.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

## Constrained problem

$$
\min_{x\in\mathcal C}f(x)
$$

에서 $\mathcal C$는 feasible set이다. Unconstrained gradient step은 feasible set 밖으로 나갈 수 있다.

## Projection

$$
\Pi_{\mathcal C}(z)=\arg\min_{x\in\mathcal C}\|x-z\|_2^2.
$$

Feasible set 안에서 $z$와 Euclidean distance가 가장 가까운 점이다.

## Projected gradient

$$
\widetilde x_{t+1}=x_t-\eta\nabla f(x_t),
\qquad
x_{t+1}=\Pi_{\mathcal C}(\widetilde x_{t+1}).
$$

Concave objective를 maximize하는 SVM dual에서는 gradient step의 부호가 plus다.

## SVM dual feasible set

$$
\mathcal C=\{\alpha:0\le\alpha_i\le1,\ y^\top\alpha=0\}.
$$

이는 box $[0,1]^n$과 hyperplane $y^\top\alpha=0$의 교집합이다.

### Box만 있을 때

$$
\Pi_{[0,1]^n}(z)_i=\min(1,\max(0,z_i)).
$$

### Equality만 있을 때

$$
\Pi(z)=z-\frac{y^\top z}{\|y\|^2}y.
$$

### 둘 다 있을 때

Box clipping이나 equality projection 하나만으로는 교집합 projection이 보장되지 않는다. 모든 constraint를 동시에 만족하는 feasible set으로 투영해야 한다.

## 연결

[Support Vector Machine](/notes/machine-learning/core-concepts/support-vector-machine/) · [../../Math & Linear Algebra/Quadratic Form과 PSD](/notes/math-&-linear-algebra/quadratic-form과-psd/) · [../../Math & Linear Algebra/부분공간 Span 직교 Projection](/notes/math-&-linear-algebra/부분공간-span-직교-projection/)
