---
title: "Bias-Variance Tradeoff"
permalink: /concepts/bias-variance-tradeoff/
source_note: "Bias-Variance Tradeoff.md"
---
# Generated from the private Obsidian vault. Do not edit here.
Squared error에서 expected prediction error를 다음처럼 분해한다.

$$\text{error}=\text{noise}+\text{bias}^2+\text{variance}.$$

- **Bias**: model family의 평균 prediction과 true function의 차이
- **Variance**: training set이 바뀔 때 learned function이 변하는 정도
- **Noise**: 제거할 수 없는 target의 무작위성

## 복잡도와의 관계

- 단순 model: 대체로 bias↑, variance↓
- 복잡한 model: 대체로 bias↓, variance↑
- feature engineering: 표현력 부족에서 오는 bias를 줄임
- regularization: variance를 줄이는 대신 bias를 늘릴 수 있음

이 분해는 average over possible training sets의 관점이다. 단일 training run의 train/test gap과 같은 말이 아니다.

## 연결

[Regularization]({{ '/concepts/regularization/' | relative_url }}) · [일반화와 모델 평가]({{ '/concepts/일반화와-모델-평가/' | relative_url }})

## 근거

Lecture 3–4 자료.

