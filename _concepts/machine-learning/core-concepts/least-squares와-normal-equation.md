---
title: "Least Squares와 Normal Equation"
permalink: /notes/machine-learning/core-concepts/least-squares와-normal-equation/
source_note: "Machine Learning/Core Concepts/Least Squares와 Normal Equation.md"
updated_at: "2026-10-02"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

# Least Squares와 Normal Equation

## 문제

$$\min_w\|Xw-y\|_2^2.$$

## 대수적 유도

$$\nabla_w\|Xw-y\|^2=2X^\top(Xw-y).$$

0으로 두면

$$X^\top Xw=X^\top y.$$

$X^\top X$가 invertible이면

$$w^*=\left(X^\top X\right)^{-1}X^\top y.$$

## 기하학적 의미

$$X^\top(y-Xw^*)=0.$$

Residual은 모든 feature column과 직교한다. (Xw^*)는 (y)의 column-space projection이다.

## Ridge

$$\min_w\|Xw-y\|^2+\lambda\|w\|^2$$

이면

$$w^*=\left(X^\top X+\lambda I\right)^{-1}X^\top y$$

형태가 된다. 강의의 평균/절반 convention에 따라 $n\lambda$나 다른 상수가 붙을 수 있다.

## 계산상 주의

Closed-form 표기는 inverse를 직접 계산하라는 뜻이 아니다. 실제 계산에서는 linear solve, QR, SVD가 더 안정적일 수 있다.

## 시험 함정

- $X^\top X$가 invertible이라는 조건 없이 inverse 공식을 무조건 쓰지 않는다.
- bias column을 추가했다면 regularization 대상에 포함할지 문제 조건을 확인한다.

