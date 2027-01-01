---
title: "Matrix Calculus"
permalink: /notes/machine-learning/math-&-linear-algebra/matrix-calculus/
source_note: "Machine Learning/Math & Linear Algebra/Matrix Calculus.md"
updated_at: "2026-10-02"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# Matrix Calculus

## 시험 범위 핵심 공식

(w,x,b)가 vector, (A)가 constant matrix일 때

$$\nabla_w\left(a^\top w\right)=a,$$

$$\nabla_w\left(w^\top Aw\right)=\left(A+A^\top\right)w,$$

(A)가 symmetric이면

$$\nabla_w\left(w^\top Aw\right)=2Aw.$$

$$\nabla_w\frac12\|w\|^2=w.$$

## Squared loss

$$L(w)=\frac12\|Xw-y\|^2.$$

Residual을 (r=Xw-y)라 두면 chain rule로

$$\nabla_wL=X^\top r=X^\top(Xw-y).$$

## Logistic loss

(z=Xw), $p=\sigma(z)$이면 binary cross-entropy의 gradient는

$$\nabla_wL=X^\top(p-y).$$

Hessian은

$$\nabla_w^2L=X^\top DX,\qquad
D=\operatorname{diag}(p_i(1-p_i)).$$

## Chain rule 순서

1. scalar loss를 intermediate score (z)로 미분한다.
2. (z=Xw)의 Jacobian을 곱한다.
3. 결과가 (w)와 같은 shape인지 확인한다.

## 시험 함정

- $\nabla_w\|Xw-y\|^2$에서 $X^\top$을 빠뜨리지 않는다.
- $w^\top Aw$의 gradient를 항상 (2Aw)라 쓰면 안 된다. (A)가 symmetric인지 확인한다.
- 강의마다 평균 (1/n), (1/2) convention이 달라 상수가 달라질 수 있다.

