---
title: "부분공간 Span 직교 Projection"
permalink: /notes/machine-learning/math-&-linear-algebra/부분공간-span-직교-projection/
source_note: "Machine Learning/Math & Linear Algebra/부분공간 Span 직교 Projection.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# 부분공간, Span, 직교, Projection

## Span과 column space

$$\operatorname{span}\left(x_1,\ldots,x_n\right)
=\left\{\sum_i\alpha_ix_i\right\}.$$

$\operatorname{col}(X)$는 (X)의 column들의 span이며, 모든 가능한 (Xw)가 사는 공간이다.

## Orthogonal decomposition

Subspace (S)에 대해 임의의 vector는

$$v=v_\parallel+v_\perp$$

로 분해되며 $v_\parallel\in S$, $v_\perp\perp S$다. Pythagorean theorem:

$$\|v\|^2=\|v_\parallel\|^2+\|v_\perp\|^2.$$

## Least-squares projection

(Xw)는 (y)를 column space of (X)에 projection한 점이다. Residual (r=y-Xw)는 column space와 직교하므로

$$X^\top r=0.$$

이 식이 normal equation이다.

## Representer theorem 연결

Weight를 training feature span에 평행/직교하게 분해하면 직교 성분은 training prediction을 바꾸지 않지만 L2 norm을 키운다. 따라서 regularized optimum은 data span 안에 있다.

## Projection matrix

(X)가 full column rank이면

$$P_X=X\left(X^\top X\right)^{-1}X^\top,$$

$$\hat y=P_Xy.$$

(P_X^2=P_X), $P_X^\top=P_X$가 성립한다.

