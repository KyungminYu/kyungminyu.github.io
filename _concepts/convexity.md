---
title: "Convexity"
permalink: /concepts/convexity/
source_note: "Convexity.md"
---
# Generated from the private Obsidian vault. Do not edit here.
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

[Gradient Descent와 SGD]({{ '/concepts/gradient-descent와-sgd/' | relative_url }}) · [손실 함수와 마진]({{ '/concepts/손실-함수와-마진/' | relative_url }})

## 근거

Lecture 2–5 자료.

