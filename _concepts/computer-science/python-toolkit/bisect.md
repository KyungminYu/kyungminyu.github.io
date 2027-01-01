---
title: "bisect"
permalink: /notes/computer-science/python-toolkit/bisect/
source_note: "Computer Science/Python Toolkit/bisect.md"
folder: "Computer Science/Python Toolkit"
---
<!-- Generated concept. Do not edit this copy. -->

## 기본 사용법

정렬된 배열에서 특정 값의 삽입 위치를 이진 탐색으로 찾는다.

```
from bisect import bisect_left, bisect_right

nums = [1, 2, 3, 3, 3, 5, 7]

bisect_left(nums, 3)   # 2
bisect_right(nums, 3)  # 5
```

|함수|반환 위치|
|---|---|
|`bisect_left(nums, x)`|x 이상인 첫 번째 위치 (>=)|
|`bisect_right(nums, x)`|x 초과인 첫 번째 위치 (>)|

- `left`: Lower Bound
    
- `right`: Upper Bound
    
- 값이 존재하지 않으면 두 함수의 반환값은 동일하다.
    
- 조건을 만족하는 원소가 없으면 `len(nums)`를 반환한다.
    

## 1. 경계값 탐색

```
# x 이상인 최솟값의 인덱스
bisect_left(nums, x)

# x 초과인 최솟값의 인덱스
bisect_right(nums, x)

# x 이하인 최댓값의 인덱스
bisect_right(nums, x) - 1

# x 미만인 최댓값의 인덱스
bisect_left(nums, x) - 1
```

## 2. 원소 개수 계산

```
n = len(nums)

# x 미만
bisect_left(nums, x)

# x 이하
bisect_right(nums, x)

# x 이상
n - bisect_left(nums, x)

# x 초과
n - bisect_right(nums, x)

# x와 동일
bisect_right(nums, x) - bisect_left(nums, x)
```

## 3. 범위 내 원소 개수

```
# L <= num <= R
bisect_right(nums, R) - bisect_left(nums, L)

# L <= num < R
bisect_left(nums, R) - bisect_left(nums, L)

# L < num <= R
bisect_right(nums, R) - bisect_right(nums, L)

# L < num < R (L < R인 경우)
bisect_left(nums, R) - bisect_right(nums, L)
```

## 4. 특정 값 존재 여부

```
i = bisect_left(nums, x)

exists = i < len(nums) and nums[i] == x
```

## 5. 탐색 범위 제한

```
bisect_left(nums, x, lo=0, hi=len(nums))
bisect_right(nums, x, lo=0, hi=len(nums))
```

탐색 범위는 `[lo, hi)`이다.

## 6. 정렬 상태를 유지하며 삽입

```
from bisect import insort_left, insort_right

insort_left(nums, x)
insort_right(nums, x)
```

## Complexity

|연산|시간 복잡도|
|---|---|
|`bisect_left`|O(log n)|
|`bisect_right`|O(log n)|
|`insort_left`|O(n)|
|`insort_right`|O(n)|

## Pitfalls

- 배열은 반드시 오름차순으로 정렬되어 있어야 한다.
    
- 반환값은 원소가 아니라 인덱스이다.
    
- 배열 접근 전 인덱스 범위를 확인한다.
    
- `insort`는 탐색이 O(log n)이지만 원소 이동 때문에 전체 O(n)이다.
    

## 핵심 암기

- **Left = x 미만인 원소 개수**
    
- **Right = x 이하인 원소 개수**
    
- **Right - Left = x와 동일한 원소 개수**
    

## Related Notes

- [Binary Search](/notes/computer-science/python-toolkit/binary-search/)
    
- Sorted Array
    
- Lower Bound and Upper Bound