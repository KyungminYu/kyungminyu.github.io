---
title: "Expectation-Maximization과 Gaussian Mixture Model"
permalink: /notes/machine-learning/core-concepts/expectation-maximization과-gaussian-mixture-model/
source_note: "Machine Learning/Core Concepts/Expectation-Maximization과 Gaussian Mixture Model.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

EM은 latent variable posterior를 추론하는 E-step과, 그 posterior 아래 expected complete-data log-likelihood를 최대화하는 M-step을 번갈아 수행한다.

$$
q^{(t+1)}(Z)=p(Z\mid X,\theta^{(t)}),
\qquad
\theta^{(t+1)}=\arg\max_\theta\mathbb E_q[\log p(X,Z\mid\theta)]
$$

GMM에서는 E-step이 responsibility를 계산한다.

$$
r_{ik}=\frac{\pi_k\mathcal N(x_i;\mu_k,\Sigma_k)}
{\sum_j\pi_j\mathcal N(x_i;\mu_j,\Sigma_j)}
$$

M-step은 responsibility-weighted mixing weight, mean, covariance를 구한다. Likelihood는 감소하지 않지만 non-convex이므로 global optimum은 보장하지 않는다.

K-means는 equal mixing weight, fixed spherical covariance, hard assignment를 사용하는 restricted GMM으로 이해할 수 있다.

관련: [K-means Clustering](/notes/common/k-means-clustering/)

