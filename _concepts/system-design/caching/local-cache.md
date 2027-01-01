---
title: "Local Cache"
permalink: /notes/system-design/caching/local-cache/
source_note: "System Design/Caching/Local Cache.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

Local Cache는 **애플리케이션 프로세스 자신의 메모리에 데이터를 저장하는 캐시**입니다.

구조:

```
Client
→ Application Server
   → Local Cache
   → Redis
   → Database
```

예를 들어 Redirect Service가 인기 URL을 자신의 메모리에 저장합니다.

```
abc123 → https://example.com
```

요청 처리 순서:

```
1. Local Cache 확인
2. 없으면 Redis 확인
3. Redis에도 없으면 DB 조회
4. 조회 결과를 Redis와 Local Cache에 저장
```

### 장점

Local Cache는 별도 서버로 네트워크 요청을 보내지 않으므로 매우 빠릅니다.

```
Local Cache 조회
→ 같은 프로세스의 메모리 접근

Redis 조회
→ 네트워크를 통해 Redis 서버 접근
```

또한 Redis에 집중되는 hot key 요청을 줄일 수 있습니다.

### 단점

서버마다 독립된 캐시를 가집니다.

```
Server 1 Local Cache → abc123 = URL A
Server 2 Local Cache → abc123 = URL A
Server 3 Local Cache → 해당 데이터 없음
```

URL이 변경되면 일부 서버는 이전 값을 계속 가지고 있을 수 있습니다.

```
Server 1 → 새로운 데이터
Server 2 → 오래된 데이터
```

그 밖에도:

- 서버 재시작 시 데이터가 사라짐
- 서버 수가 늘어나면 중복 데이터가 많아짐
- 모든 서버의 캐시를 동시에 무효화하기 어려움
- 캐시가 애플리케이션 메모리를 차지함

### 대표 구현

- Java: Caffeine, Guava Cache
- Python: dictionary, `functools.lru_cache`
- 일반적인 LRU Cache

### 언제 사용하는가?

- 아주 자주 읽히는 hot data
- 데이터가 조금 오래돼도 괜찮은 경우
- 크기가 작고 TTL이 짧은 데이터
- Redis 요청까지 줄이고 싶은 경우

URL Shortener에서는 인기 URL을 수 초간 Local Cache에 저장할 수 있습니다.

```
Local Cache TTL: 5초
Redis TTL: 1시간
DB: 원본 데이터
```

한 문장으로 정리하면:

> Local Cache는 애플리케이션 서버 내부 메모리에 데이터를 저장해 가장 빠르게 조회할 수 있지만, 서버별 데이터 불일치와 무효화 문제가 있는 캐시입니다.