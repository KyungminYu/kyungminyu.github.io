---
title: "Redis"
permalink: /notes/system-design/caching/redis/
source_note: "System Design/Caching/Redis.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

Redis는 데이터를 주로 메모리에 저장하여 매우 빠르게 읽고 쓸 수 있는 **인메모리 데이터 저장소**이다.

```
Redis = Remote Dictionary Server
```

기본적으로 Key - Value 구조를 가진다.

**Redis 가 빠른 이유**
	- 데이터를 주로 RAM에 저장
	- Key 기반 조회가 단순함
	- 네트워크 서버이지만 DB의 복잡한 SQL처리보다 가벼움
	- 단일 명령을 효율적으로 처리

**지원하는 주요 자료구조**
Redis는 단순 문자열 외에도 여러 자료구조를 제공합니다.

- String: 캐시, 세션, 토큰
- Hash: 객체 필드
- List: 간단한 작업 목록
- Set: 중복 없는 값
- Sorted Set: 순위표
- Stream: 이벤트 처리
- Counter: 조회수, rate limiting

**캐시 외의 활용**
Redis는 캐시 전용 기술이 아니다.
- Session 저장
- Rate limiting
- 분산 Lock
- 실시간 순위표
- Pub/Sub
- 작업 Queue
- 임시 인증 코드
- 카운터

**TTL**
Redis는 키마다 만료 시간을 설정할 수 있음

```
SET url:abc123 "https://example.com" EX 3600
```

1시간이 지나면 해당 키는 만료되어 더 이상 조회되지 않음

**데이터 보존과 고가용성**
Redis는 메모리 기반이지만 설정에 따라 디스크에도 데이터를 기록할 수 있음
- RDB: 일정 시점의 snapshot 저장
- AOF: 수행한 쓰기 명령을 기록
- Replication: 복제본 생성
- Sentinel 또는 Cluster: 장애 대응 및 분산

하지만 캐시로 사용할 때는 Redis의 데이터가 사라져도 DB에서 다시 채울 수 있도록 설계하는 것이 일반적임

```
Redis = 빠른 복사본
Database = 원본 데이터
```

한 문장으로 정리하면:

> Redis는 key-value 데이터와 다양한 자료구조를 메모리에서 빠르게 처리하며, 캐시·세션·카운터·rate limiting 등에 사용하는 인메모리 데이터 저장소입니다.