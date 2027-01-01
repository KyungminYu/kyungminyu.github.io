---
title: "Eigenvalue와 SVD"
permalink: /notes/machine-learning/math-&-linear-algebra/eigenvalue와-svd/
source_note: "Machine Learning/Math & Linear Algebra/Eigenvalue와 SVD.md"
updated_at: "2026-10-02"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

# Eigenvalue와 SVD

## Eigenvalue

$$Av=\lambda v.$$

(v)는 matrix action에서 방향이 유지되고 크기만 $\lambda$배 되는 eigenvector다. Symmetric matrix는 orthonormal eigenvectors와 real eigenvalues를 가진다.

## PSD 판정

Symmetric matrix가 PSD인 것과 모든 eigenvalue가 nonnegative인 것은 동치다.

## SVD

임의의 $X\in\mathbb R^{n\times d}$는

$$X=U\Sigma V^\top$$

로 분해된다.

- (U): sample/output space directions
- (V): feature/parameter space directions
- $\Sigma$: singular values
- nonzero singular value 수 = rank

## Least squares와 작은 singular value

작은 singular value 방향은 inverse에서 크게 증폭되어 noise에 민감하다. Ridge는 각 direction의 division을 완화하여 안정화한다.

## Rank-1 approximation

가장 큰 singular value/vector만 남기면 best rank-1 approximation을 얻는다. Lecture 1의 benchmark score matrix가 단일 latent capability로 설명되는지 보는 관점과 연결된다.

## 시험 함정

- Eigen-decomposition은 일반적으로 square matrix에, SVD는 rectangular matrix에도 적용된다.
- Rank-1이라는 말은 row/column이 하나라는 뜻이 아니라 독립 direction이 하나라는 뜻이다.

