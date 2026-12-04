---
title: "K-means Clustering"
permalink: /concepts/k-means-clustering/
source_note: "K-means Clustering.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# K-means Clustering

K-means는 data를 $K$개의 centroid로 압축하며 within-cluster squared distance를 최소화한다.

$$
J=\sum_i\|x_i-\mu_{z_i}\|_2^2
$$

Lloyd's algorithm은 nearest-centroid assignment와 cluster mean update를 반복한다.

$$
z_i\leftarrow\arg\min_k\|x_i-\mu_k\|_2^2,
\qquad
\mu_k\leftarrow\frac1{|C_k|}\sum_{i:z_i=k}x_i
$$

각 step은 objective를 증가시키지 않고 finite assignment 때문에 유한 step에 멈추지만, non-convex이므로 global optimum은 보장하지 않는다. Initialization, tie-breaking, outlier, spherical-cluster 가정에 주의한다.

시험에서는 squared distance table, centroid update, convergence 판단, final objective를 손으로 계산하는 연습이 최우선이다.

관련: CSCI 567 - Lecture 06 - Unsupervised Learning and Exam Review, [Expectation-Maximization과 Gaussian Mixture Model]({{ '/concepts/expectation-maximization과-gaussian-mixture-model/' | relative_url }}), [내적 Norm 거리]({{ '/concepts/내적-norm-거리/' | relative_url }})

