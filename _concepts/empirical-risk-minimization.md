---
title: "Empirical Risk Minimization"
permalink: /concepts/empirical-risk-minimization/
source_note: "Empirical Risk Minimization.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# Empirical Risk Minimization

Training sample에서 평균 loss가 가장 작은 parameter를 선택한다.

$$\hat R(w)=\frac1n\sum_{i=1}^n\ell(f_w(x_i),y_i),\qquad
w^*=\arg\min_w\hat R(w).$$

## 해석

ERM은 학습 문제를 **model family + loss + optimization**으로 분해한다.

- model family가 너무 제한되면 high bias
- 너무 유연하면 empirical risk는 낮아져도 high variance 가능
- optimization이 실패하면 ERM optimum에 도달하지 못함
- regularization을 더하면 empirical risk만이 아니라 complexity도 함께 최소화

## 연결

[선형 모델]({{ '/concepts/선형-모델/' | relative_url }}) · [Gradient Descent와 SGD]({{ '/concepts/gradient-descent와-sgd/' | relative_url }}) · [Regularization]({{ '/concepts/regularization/' | relative_url }}) · [일반화와 모델 평가]({{ '/concepts/일반화와-모델-평가/' | relative_url }})

## 근거

Lecture 1–3 개인 노트 및 slides.

