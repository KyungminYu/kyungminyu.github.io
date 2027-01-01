---
title: "Quadratic Form과 PSD"
permalink: /notes/machine-learning/math-&-linear-algebra/quadratic-form과-psd/
source_note: "Machine Learning/Math & Linear Algebra/Quadratic Form과 PSD.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# Quadratic Form과 PSD

## Quadratic form

$$q(v)=v^\top Av.$$

Symmetric matrix (A)가

- PSD: 모든 (v)에 대해 $v^\top Av\ge0$
- PD: 모든 $v\ne0$에 대해 $v^\top Av>0$

## $X^\top X$가 PSD인 이유

$$v^\top X^\top Xv=(Xv)^\top(Xv)=\|Xv\|^2\ge0.$$

Full column rank이면 $Xv=0\Rightarrow v=0$이므로 PD다.

## Convexity와 Hessian

두 번 미분 가능한 scalar function에서

$$\nabla^2f(w)\succeq0\quad\forall w$$

이면 (f)는 convex다. Hessian이 PD이면 strict convexity와 unique minimizer를 기대할 수 있다.

## Logistic Hessian

$$H=X^\top DX,\qquad D_{ii}=p_i(1-p_i)\ge0.$$

$$v^\top Hv=\|D^{1/2}Xv\|^2\ge0.$$

## Regularization 효과

Ridge는 Hessian에 $\lambda I$를 더한다. Eigenvalue가 $\mu_j$였다면 $\mu_j+\lambda$가 되어 flat direction을 줄이고 conditioning을 개선한다.

