---
title: "Reverse Proxy Cache"
permalink: /notes/system-design/caching/reverse-proxy-cache/
source_note: "System Design/Caching/Reverse Proxy Cache.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

Reverse Proxy Cache는 애플리케이션 서버 앞에 위치한 Reverse Proxy가 HTTP 응답을 저장했다가 동일한 요청에 대신 응답하는 캐시

**기본 구조**
Client
→ Reverse Proxy Cache
→ Application Server
→ Database

사용 예시: NGINX, Varnish

**동작 방식**
1st request:
1. Client -> NGINX: GET /product/123
2. NGINX에 캐시 없음
3. NGINX -> Application Server 
4. Application Server가 응답 생성
5. NGINX가 응답을 캐싱
6. Client에게 응답

2nd request:
1. Client -> NGINX: GET /product/123
2. NGINX에서 Cache hit
3. Application Server를 호출하지 않고 바로 응답

이러한 구조로 애플리케이션 서버와 DB가 처리할 요청을 줄일 수 있다.

[Redis](/notes/system-design/caching/redis/)와의 차이
Reverse Proxy Cache는 완성된 HTTP 응답 전체를 캐싱한다.

Redis는 애플리케이션이 사용하는 데이터를 캐싱한다.

[Edge Cache](/notes/system-design/caching/edge-cache/)와의 차이
둘다 HTTP응답을 캐싱하지만 위치가 다르다.