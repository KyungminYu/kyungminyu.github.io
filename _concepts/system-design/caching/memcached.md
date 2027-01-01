---
title: "Memcached"
permalink: /notes/system-design/caching/memcached/
source_note: "System Design/Caching/Memcached.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

**Memcached**는 데이터를 메모리에 `key → value` 형태로 저장하는 단순한 **분산 인메모리 캐시 시스템**입니다.

```
Key: url:abc123
Value: https://example.com
```

주목적은 DB나 API에서 가져온 결과를 임시 저장하여 반복 작업을 줄이는 것입니다.

## 특징

- 데이터를 메모리에 저장하여 빠름
- 단순한 key-value 구조
- TTL 지원
- 여러 캐시 서버로 데이터 분산 가능
- 메모리가 부족하면 오래 사용되지 않은 데이터를 제거
- 캐시 데이터가 사라져도 원본 DB에서 복구하는 구조에 적합

## Redis와 차이

|구분|Memcached|Redis|
|---|---|---|
|주목적|단순 캐싱|캐시 및 범용 인메모리 저장소|
|자료구조|단순 key-value|String, Hash, List, Set, Sorted Set 등|
|TTL|지원|지원|
|데이터 영속화|기본적으로 지원하지 않음|RDB·AOF 지원|
|복제 및 장애 대응|자체 기능이 제한적|Replication, Sentinel, Cluster 지원|
|복잡도|단순하고 가벼움|기능이 많고 상대적으로 복잡함|
|대표 용도|DB 조회 결과 캐싱|캐시, 세션, 순위표, rate limiting, lock|

## 여러 서버에 분산하는 방법

Memcached 서버들은 서로 데이터를 자동으로 공유하지 않습니다. 일반적으로 클라이언트가 키를 기준으로 어느 서버에 저장할지 결정합니다.

```
hash(key)
→ Memcached Server 1, 2 또는 3 선택
```

예:

```
url:abc123 → Server 1
url:def456 → Server 2
```

서버가 추가되거나 제거되면 많은 키의 위치가 바뀔 수 있으므로 consistent hashing을 사용할 수 있습니다.

## 단점

- 캐시 외의 복잡한 기능이 적음
- 서버가 재시작되면 데이터가 사라짐
- 기본적으로 데이터 영속화를 제공하지 않음
- 서버 간 복제와 자동 장애 조치가 제한적
- 복잡한 객체 연산이나 순위표 등에 부적합

하지만 캐시는 원래 사라져도 DB에서 다시 생성할 수 있으므로, 단순 캐싱만 필요하다면 이러한 특성이 큰 문제가 아닐 수도 있습니다.

## 언제 선택할까?

```
단순한 DB 조회 결과 캐싱
→ Memcached도 적합

캐시 + replication + 다양한 자료구조
→ Redis가 적합
```

한 문장으로 정리하면:

> Memcached는 단순한 key-value 데이터를 여러 메모리 서버에 분산해 저장하여 DB 조회를 줄이는 가벼운 캐시 시스템입니다.