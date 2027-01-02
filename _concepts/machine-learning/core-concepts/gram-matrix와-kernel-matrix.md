---
title: "Gram Matrix와 Kernel Matrix"
permalink: /notes/machine-learning/core-concepts/gram-matrix와-kernel-matrix/
source_note: "Machine Learning/Core Concepts/Gram Matrix와 Kernel Matrix.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Gram Matrix와 Kernel Matrix

## Gram matrix

Vectors $z_1,\ldots,z_n$의 Gram matrix는

$$G_{ij}=z_i^\top z_j.$$

Matrix (Z)의 row가 $z_i^\top$이면

$$G=ZZ^\top.$$

## 성질

1. Symmetric: $G^\top=G$
2. PSD:

$$c^\top Gc=c^\top ZZ^\top c=\|Z^\top c\|^2\ge0.$$

3. $G_{ii}=\|z_i\|^2$

## Kernel matrix

Feature map $\phi$에 대해

$$K_{ij}=k(x_i,x_j)=\phi(x_i)^\top\phi(x_j).$$

즉 kernel matrix는 feature-space Gram matrix다.

## Feature Gram vs sample Gram

- $X^\top X\in\mathbb R^{d\times d}$: feature끼리의 관계
- $XX^\top\in\mathbb R^{n\times n}$: sample끼리의 관계

Kernel method는 후자를 explicit feature 없이 계산한다.

## 시험 판정

주어진 finite matrix가 kernel Gram matrix 후보라면 최소한 symmetric PSD여야 한다. Negative eigenvalue나 어떤 (c)에 대해 $c^\top Kc<0$가 나오면 valid Gram matrix가 아니다.

## 연결

[Kernel Method](/notes/machine-learning/core-concepts/kernel-method/) · [../../Math & Linear Algebra/Quadratic Form과 PSD](/notes/math-&-linear-algebra/quadratic-form과-psd/) · [../../Math & Linear Algebra/행렬 곱과 Shape 추적](/notes/math-&-linear-algebra/행렬-곱과-shape-추적/)

