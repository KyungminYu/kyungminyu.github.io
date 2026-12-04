---
title: "행렬 곱과 Shape 추적"
permalink: /concepts/행렬-곱과-shape-추적/
source_note: "행렬 곱과 Shape 추적.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# 행렬 곱과 Shape 추적

## 핵심 규칙

$A\in\mathbb R^{m\times n}$, $B\in\mathbb R^{n\times p}$이면

$$AB\in\mathbb R^{m\times p}.$$

행렬 곱은 일반적으로 교환법칙이 성립하지 않는다: $AB\ne BA$.

## Linear regression 예

$$X_{n\times d}w_{d\times1}=\hat y_{n\times1}.$$

$$X^\top_{d\times n}(Xw-y)_{n\times1}
=\nabla_w L_{d\times1}.$$

$$X^\top_{d\times n}X_{n\times d}=d\times d.$$

## Kernel 예

$\Phi\in\mathbb R^{n\times d'}$, $\alpha\in\mathbb R^n$이면

$$w=\Phi^\top\alpha\in\mathbb R^{d'},$$

$$K=\Phi\Phi^\top\in\mathbb R^{n\times n},$$

$$\Phi w=\Phi\Phi^\top\alpha=K\alpha\in\mathbb R^n.$$

## Outer product와 inner product

- $x^\top y$: scalar inner product
- $xy^\top$: matrix outer product

$x\in\mathbb R^d$이면 $xx^\top$는 $d\times d$, $x^\top x$는 scalar다.

## 시험 체크

- [ ] (X,w,y)의 shape만 보고 가능한 gradient 식을 고를 수 있다.
- [ ] primal $d'\times d'$와 dual $n\times n$ system을 구분할 수 있다.
- [ ] outer product와 inner product를 혼동하지 않는다.

