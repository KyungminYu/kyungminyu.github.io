---
title: "Database Buffer Cache"
permalink: /notes/system-design/caching/database-buffer-cache/
source_note: "System Design/Caching/Database Buffer Cache.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

Database Buffer Cache는 데이터베이스가 디스크의 데이털르 메모리에 올려두고 재사용하는 내부 캐시

```
Application 
-> DataBase
	-> Buffer cache
	-> Disk
```
DB에 SQL을 요청하면 데이터베이스는 먼저 Buffer Cache를 확인한다.

읽기 과정
Cache hit:

```
1. Application이 SQL요청
2. DB가 Buffer Cache 확인
3. 필요한 페이지가 메모리에 있음
4. 메모리에서 읽어서 결과 반환
```

Cache miss:
```
1. DB가 Buffer Cache 확인
2. 필요한 페이지가 없음
3. Disk에서 페이지를 읽음
4. Buffer Cache에 저장
5. 결과 반환
```

**무엇을 저장하는가?**

일반적으로 개별 객체나 HTTP 응답이 아니라 **DB page**를 저장
DB page는 테이블 또는 인덱스 데이터가 들어 있는 일정 크기의 블록.

```
DB Page
├── Row 1
├── Row 2
├── Row 3
└── Index data
```

대표적인 예:
- PostgreSQL: `shared_buffers`
- MySQL InnoDB: `buffer pool`
- SQL Server: `buffer pool`

**쓰기 과정**

데이터를 수정할 때도 먼저 메모리의 페이지가 변경될 수 있음

```
UPDATE 실행
→ Buffer Cache의 page 변경
→ Dirty Page로 표시
→ 이후 Disk에 기록
```

DB는 WAL이나 transaction log 등을 사용해 장애가 발생해도 데이터를 복구할 수 있게 합니다.

***[Redis](/notes/system-design/caching/redis/)와 차이***

| 구분     | Database Buffer Cache | Redis             |
| ------ | --------------------- | ----------------- |
| 위치     | DB 내부                 | DB 외부의 별도 서버      |
| 관리 주체  | DB가 자동 관리             | 애플리케이션이 직접 사용     |
| 저장 단위  | Table·Index Page      | Key-Value 또는 자료구조 |
| SQL 실행 | 여전히 필요                | DB 요청 자체를 생략 가능   |
| 네트워크   | DB까지 요청해야 함           | Redis까지 요청        |
| 일관성    | DB가 직접 관리             | 무효화 전략 필요         |

예를 들어:

```
Redis:
abc123 → https://example.com
```

```
Database Buffer Cache:
url_mappings 테이블의 page와 index page
```

Redis에 데이터가 있으면 DB를 아예 호출하지 않을 수 있습니다. Database Buffer Cache에 데이터가 있어도 SQL parsing, connection, index 탐색 등의 DB 작업은 여전히 발생합니다.

**장점**
- 애플리케이션 변경 없이 DB가 자동으로 관리
- 디스크 읽기를 크게 줄임
- 테이블과 인덱스 조회 속도 향상
- 데이터 일관성을 DB가 관리

**단점**
- 요청은 여전히 DB에 도달함
- SQL 실행과 connection 비용은 그대로 발생
- DB CPU와 connection이 병목이 될 수 있음
- 캐시 크기가 DB 서버 메모리에 제한됨
- DB 서버 장애 시 해당 메모리 캐시는 사라짐


한 문장으로 정리하면:
> Database Buffer Cache는 DB가 자주 사용하는 테이블과 인덱스 페이지를 메모리에 보관하여 디스크 접근을 줄이는 내부 캐시지만, 애플리케이션의 DB 요청 자체를 제거하지는 못합니다.