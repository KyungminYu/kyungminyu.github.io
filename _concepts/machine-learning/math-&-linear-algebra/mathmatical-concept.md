---
title: "Mathmatical Concept"
permalink: /notes/machine-learning/math-&-linear-algebra/mathmatical-concept/
source_note: "Machine Learning/Math & Linear Algebra/Mathmatical Concept.md"
updated_at: "2026-12-03"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# Mathmatical Concept

> [!important] 시험 대비용 사용법
> 공식을 읽는 문서가 아니라, 강의 문제의 식을 직접 전개할 때 막히는 선형대수 단계를 빠르게 복습하는 문서 모음이다.

## 1. 계산 시작 전

1. [벡터와 행렬 표기](/notes/machine-learning/math-&-linear-algebra/벡터와-행렬-표기/)에서 (n,d)와 row/column convention을 고정한다.
2. [행렬 곱과 Shape 추적](/notes/machine-learning/math-&-linear-algebra/행렬-곱과-shape-추적/)으로 모든 항의 shape를 확인한다.
3. scalar objective인지, vector gradient인지, matrix Hessian인지 표시한다.

## 2. 회귀와 최적화

- [Matrix Calculus](/notes/machine-learning/math-&-linear-algebra/matrix-calculus/): squared/logistic loss gradient
- [Least Squares와 Normal Equation](/notes/machine-learning/core-concepts/least-squares와-normal-equation/): closed form과 residual orthogonality
- [Quadratic Form과 PSD](/notes/machine-learning/math-&-linear-algebra/quadratic-form과-psd/): Hessian과 convexity 판정
- [Constrained Optimization과 Projected Gradient Descent](/notes/machine-learning/core-concepts/constrained-optimization과-projected-gradient-descent/): feasible set, projection, SVM dual
- [Rank Inverse Pseudoinverse](/notes/machine-learning/math-&-linear-algebra/rank-inverse-pseudoinverse/): inverse가 없는 경우와 여러 해

## 3. 기하와 분류

- [내적 Norm 거리](/notes/machine-learning/math-&-linear-algebra/내적-norm-거리/): margin, Cauchy-Schwarz, L1/L2
- [부분공간 Span 직교 Projection](/notes/machine-learning/math-&-linear-algebra/부분공간-span-직교-projection/): least squares, representer theorem

## 4. Kernel과 차원

- [Gram Matrix와 Kernel Matrix](/notes/machine-learning/core-concepts/gram-matrix와-kernel-matrix/): $X^\top X$, $XX^\top$, PSD
- [Eigenvalue와 SVD](/notes/machine-learning/math-&-linear-algebra/eigenvalue와-svd/): rank, conditioning, rank-1 structure

