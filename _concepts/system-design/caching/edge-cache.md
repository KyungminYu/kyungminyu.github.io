---
title: "Edge Cache"
permalink: /notes/system-design/caching/edge-cache/
source_note: "System Design/Caching/Edge Cache.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

Edge cache는 사용자와 가까운 edge server에 컨텐츠나 HTTP응답을 저장하는 방식
CND Edge Server
-> Cache
	-> image.png
	-> vider.mp4
	-> GET /abc의 redirect 응답?

캐시된 데이터가 있으면 original server까지 요청을 보내지 않고 edge server가 바로 응답한다.

Cache hit:
User -> Edge Cache -> 응답

Cache miss:
User -> Edge Cache -> Original Server -> 응답 후 캐싱

**단점: 요청이 원본 서버에 도달하지 않아 원본 서버 기준의 통계가 누락될 수 있으며, 실제 데이터 변경 시 캐시 무효화 전까지 오래된 데이터가 제공될 수 있다.**