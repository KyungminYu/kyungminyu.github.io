---
title: "Principal Component Analysis"
permalink: /concepts/principal-component-analysis/
source_note: "Principal Component Analysis.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# Principal Component Analysis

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

관련: CSCI 567 - Lecture 06 - Unsupervised Learning and Exam Review, [Eigenvalue와 SVD]({{ '/concepts/eigenvalue와-svd/' | relative_url }}), [부분공간 Span 직교 Projection]({{ '/concepts/부분공간-span-직교-projection/' | relative_url }})

