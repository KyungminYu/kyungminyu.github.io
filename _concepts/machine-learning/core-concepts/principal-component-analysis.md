---
title: "Principal Component Analysis"
permalink: /notes/machine-learning/core-concepts/principal-component-analysis/
source_note: "Machine Learning/Core Concepts/Principal Component Analysis.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

PCA는 centered data를 variance가 가장 큰 orthogonal direction으로 projection하는 unsupervised dimensionality-reduction 방법이다.

$$
\Sigma=\frac1n\sum_i(x_i-\bar x)(x_i-\bar x)^\top,
\qquad
v_1=\arg\max_{\|v\|=1}v^\top\Sigma v
$$

Lagrange stationarity에서 $\Sigma v=\lambda v$를 얻으므로 covariance의 top eigenvectors가 principal components다.

$$
z=V_k^\top(x-\bar x),
\qquad
\hat x=\bar x+V_kV_k^\top(x-\bar x)
$$

평균 reconstruction error는 $\sum_{j=k+1}^d\lambda_j$이므로 maximum captured variance와 minimum reconstruction error는 동치다.

시험에서는 centering의 필요성, eigenvector 유도, explained variance, projection/reconstruction 계산을 함께 묻기 쉽다.

관련: [../../Math & Linear Algebra/Eigenvalue와 SVD](/notes/math-&-linear-algebra/eigenvalue와-svd/), [../../Math & Linear Algebra/부분공간 Span 직교 Projection](/notes/math-&-linear-algebra/부분공간-span-직교-projection/)

