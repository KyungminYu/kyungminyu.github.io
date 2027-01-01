---
title: "Convexity"
permalink: /notes/machine-learning/math-&-linear-algebra/convexity/
source_note: "Machine Learning/Math & Linear Algebra/Convexity.md"
updated_at: "2026-12-30"
folder: "Machine Learning/Math & Linear Algebra"
---
<!-- Generated concept. Do not edit this copy. -->

함수 (f)가 convex이면 임의의 (x,y)와 $t\in[0,1]$에 대해

$$f(tx+(1-t)y)\le tf(x)+(1-t)f(y).$$

## 중요한 결과

- differentiable convex function에서 $\nabla f(w)=0$인 점은 global minimum
- Hessian이 모든 점에서 PSD이면 convex
- strict convexity가 있으면 minimum이 유일

## 수업의 예

- squared loss: Hessian이 $X^\top X$ 꼴이므로 PSD
- logistic loss: Hessian이 $X^\top DX$, $D\succeq0$
- perceptron/hinge loss: convex지만 kink에서 미분 불가능
- sigmoid 함수 자체가 convex인 것은 아니지만 logistic loss는 convex

Convexity는 optimization landscape에 관한 성질이지 generalization 보장이 아니다.

## 연결

[Gradient Descent와 SGD](/notes/machine-learning/core-concepts/gradient-descent와-sgd/) · [손실 함수와 마진](/notes/machine-learning/core-concepts/손실-함수와-마진/)

