---
title: "Differential Privacy"
permalink: /notes/common/differential-privacy/
source_note: "Common/Differential Privacy.md"
updated_at: "2027-01-01"
folder: "Common"
---
<!-- Generated concept. Do not edit this copy. -->

## Why DP is required

차등 프라이버시(Differential Privacy, DP)의 목적은 **개인을 보호하면서 집단에 대한 유용한 통계를 얻는 것**이다.

- 개인이 아니라 집단의 경향이 필요하다.
- 데이터를 유용하게 분석하면서도 개인의 포함 여부나 개인 정보가 드러나지 않아야 한다.
- 핵심 질문은 “개인의 데이터를 포함하거나 제외했을 때 분석 결과가 얼마나 달라지는가?”이다.

개인 한 명의 데이터가 들어가거나 빠지더라도 결과가 크게 달라지지 않게 만들면, 결과만 보고 그 사람이 데이터셋에 포함됐는지 추론하기 어려워진다. 이를 위해 보통 결과에 **무작위성(randomness)**, 즉 통계적 노이즈를 추가한다.

## 익명화만으로 충분하지 않은 이유

이름이나 개인 식별자를 제거하는 것만으로는 충분하지 않다.

- 공개된 다른 데이터와 결합하면 개인을 다시 식별할 수 있다.
- 데이터 자체뿐 아니라 분석 결과로부터도 개인 정보를 추론할 수 있다.
- 따라서 “식별자를 지웠다”는 사실만으로 프라이버시가 보장되지는 않는다.

DP는 데이터의 공개 여부가 아니라 **분석 알고리즘의 출력이 개인 한 명의 참여에 얼마나 민감한지**를 제어하는 방식이다.

## 인접 데이터셋(Neighboring datasets)

DP는 하나의 행만 다른 두 데이터셋을 비교한다.

- $D$: 한 개인의 데이터가 포함된 데이터셋
- $D'$: 그 개인의 데이터가 제외된 데이터셋

두 데이터셋에 같은 무작위 알고리즘 $M$을 적용했을 때, 결과 분포가 충분히 비슷해야 한다.

$$
\Pr[M(D) \in S] \le e^\varepsilon \Pr[M(D') \in S] + \delta
$$

즉, 출력만 보고 특정 개인이 데이터에 포함됐는지를 알아내기 어려워야 한다.

## 프라이버시 파라미터

### $\varepsilon$ (epsilon)

$\varepsilon$은 프라이버시 보장의 강도를 결정한다.

- $\varepsilon$이 작을수록: 두 출력 분포가 더 비슷함 → 프라이버시 강함, 노이즈 큼
- $\varepsilon$이 클수록: 더 정확한 결과 → 프라이버시 약함, 노이즈 작음

따라서 프라이버시와 정확도(utility) 사이에는 trade-off가 있다.

### $\delta$ (delta)

$\delta$는 엄격한 $\varepsilon$-DP 보장이 깨질 수 있는 매우 작은 확률을 허용한다. $(\varepsilon, \delta)$-DP에서는 이 실패 확률을 충분히 작게 정한다.

## 민감도(Sensitivity)

민감도는 개인 한 명의 데이터가 바뀌었을 때 쿼리 결과가 최대 얼마나 변할 수 있는지를 나타낸다.

$$
\Delta f = \max_{D \sim D'} \lVert f(D)-f(D') \rVert
$$

민감도가 클수록 더 많은 노이즈가 필요하다. 따라서 실제 적용에서는 한 개인이 결과에 기여할 수 있는 범위를 제한한다.

- 값의 범위를 제한하는 **clipping**
- 개인별 기여 횟수를 제한하는 **contribution limits/bounds**

## 노이즈를 더하는 메커니즘

데이터 자체를 무작정 훼손하는 것이 아니라, 쿼리의 민감도와 원하는 프라이버시 수준에 맞춰 출력에 노이즈를 더한다.

- **Laplace mechanism**: 주로 순수 $\varepsilon$-DP에 사용
- **Gaussian mechanism**: 주로 $(\varepsilon, \delta)$-DP에 사용

노이즈의 크기는 대체로 민감도가 클수록 커지고, $\varepsilon$이 클수록 작아진다.

## 핵심 직관

> 이 데이터베이스에 특정 개인의 데이터가 있든 없든, 분석 결과의 분포가 거의 같아야 한다.

그러면 공격자는 결과를 보더라도 그 개인의 참여 여부나 민감한 정보를 높은 확신으로 추론하기 어렵다. DP는 개인 정보를 전혀 사용하지 않는 방법이 아니라, **개인 정보 사용으로 인해 추가되는 프라이버시 위험을 수학적으로 제한하는 방법**이다.

## 연결

[데이터 분할과 평가 누수](/notes/machine-learning/core-concepts/데이터-분할과-평가-누수/) · [../Math & Linear Algebra/통계적 추론](/notes/math-&-linear-algebra/통계적-추론/)
