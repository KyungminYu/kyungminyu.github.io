---
title: "Mathmatical Concept"
permalink: /concepts/mathmatical-concept/
source_note: "Mathmatical Concept.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# Mathmatical Concept

> [!important] 시험 대비용 사용법
> 공식을 읽는 문서가 아니라, 강의 문제의 식을 직접 전개할 때 막히는 선형대수 단계를 빠르게 복습하는 문서 모음이다.

## 1. 계산 시작 전

1. [벡터와 행렬 표기]({{ '/concepts/벡터와-행렬-표기/' | relative_url }})에서 (n,d)와 row/column convention을 고정한다.
2. [행렬 곱과 Shape 추적]({{ '/concepts/행렬-곱과-shape-추적/' | relative_url }})으로 모든 항의 shape를 확인한다.
3. scalar objective인지, vector gradient인지, matrix Hessian인지 표시한다.

## 2. 회귀와 최적화

- [Matrix Calculus]({{ '/concepts/matrix-calculus/' | relative_url }}): squared/logistic loss gradient
- [Least Squares와 Normal Equation]({{ '/concepts/least-squares와-normal-equation/' | relative_url }}): closed form과 residual orthogonality
- [Quadratic Form과 PSD]({{ '/concepts/quadratic-form과-psd/' | relative_url }}): Hessian과 convexity 판정
- [Constrained Optimization과 Projected Gradient Descent]({{ '/concepts/constrained-optimization과-projected-gradient-descent/' | relative_url }}): feasible set, projection, SVM dual
- [Rank Inverse Pseudoinverse]({{ '/concepts/rank-inverse-pseudoinverse/' | relative_url }}): inverse가 없는 경우와 여러 해

## 3. 기하와 분류

- [내적 Norm 거리]({{ '/concepts/내적-norm-거리/' | relative_url }}): margin, Cauchy-Schwarz, L1/L2
- [부분공간 Span 직교 Projection]({{ '/concepts/부분공간-span-직교-projection/' | relative_url }}): least squares, representer theorem

## 4. Kernel과 차원

- [Gram Matrix와 Kernel Matrix]({{ '/concepts/gram-matrix와-kernel-matrix/' | relative_url }}): $X^\top X$, $XX^\top$, PSD
- [Eigenvalue와 SVD]({{ '/concepts/eigenvalue와-svd/' | relative_url }}): rank, conditioning, rank-1 structure

## 시험 직전 최소 체크

- [ ] $\nabla_w\|Xw-y\|^2=2X^\top(Xw-y)$를 유도한다.
- [ ] $v^\top X^\top Xv=\|Xv\|^2$로 PSD를 보인다.
- [ ] $X^\top(y-Xw)=0$을 projection으로 설명한다.
- [ ] $w=\Phi^\top\alpha\Rightarrow\Phi w=K\alpha$의 shape를 맞춘다.
- [ ] $y(w^\top x+b)/\|w\|$가 geometric margin인 이유를 설명한다.
