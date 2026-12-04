---
title: "Rank Inverse Pseudoinverse"
permalink: /concepts/rank-inverse-pseudoinverse/
source_note: "Rank Inverse Pseudoinverse.md"
---
# Generated from the private Obsidian vault. Do not edit here.
# Rank, Inverse, Pseudoinverse

## Rank

Rank는 independent한 row/column direction의 수다.

$$\operatorname{rank}(X)\le\min(n,d).$$

## Invertibility

Square matrix $A\in\mathbb R^{d\times d}$가 invertible이려면 rank가 (d)여야 한다. 동치 조건:

- null space가 $\{0\}$
- determinant가 0이 아님
- 모든 eigenvalue가 0이 아님

## $X^\top X$ 조건

$X^\top X$가 invertible인 것은 (X)가 full column rank일 때다. (d>n)이면 full column rank가 불가능하므로 일반적으로 singular하다.

## Pseudoinverse

Moore–Penrose pseudoinverse를 쓰면 least-squares minimum-norm solution을

$$w^*=X^+y$$

로 표현할 수 있다. Full column rank이면

$$X^+=\left(X^\top X\right)^{-1}X^\top.$$

## Null space와 여러 해

(Xw=y)의 한 해가 (w_0)이고 $v\in\operatorname{null}(X)$이면

$$X(w_0+v)=y.$$

따라서 overparameterized system에서는 여러 interpolation solution이 존재할 수 있다. 0에서 시작한 GD가 minimum-norm solution을 선택한다는 implicit bias와 연결된다.

## 시험 체크

- [ ] (n,d,rank)로 inverse 존재 가능성을 판단할 수 있다.
- [ ] null-space direction이 prediction을 바꾸지 않는 이유를 설명할 수 있다.

