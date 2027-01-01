---
title: "REST vs RPC"
permalink: /notes/system-design/apis-&-networking/rest-vs-rpc/
source_note: "System Design/APIs & Networking/REST vs RPC.md"
updated_at: "2026-11-23"
folder: "System Design/APIs & Networking"
---
<!-- Generated concept. Do not edit this copy. -->

| 구분          | [REST](/notes/system-design/apis-&-networking/rest/)                                  | [RPC](/notes/system-design/apis-&-networking/rpc/) (gRPC, JSON-RPC 등)                              |
| ----------- | ----------------------------------------- | ------------------------------------------------------- |
| 설계 중심       | 리소스(명사) 중심 — "무엇을 다룰 것인가"                 | 액션/함수(동사) 중심 — "무슨 작업을 실행할 것인가"                         |
| 엔드포인트 형태    | 자원 경로 표현 (예: /orders/123)                 | 작업명·함수명 포함 (예: /cancelOrder, /OrderService/CancelOrder) |
| HTTP 메서드 활용 | GET, POST, PUT, PATCH, DELETE의 의미를 엄격히 구분 | 주로 POST(또는 HTTP/2 스트림) 하나만 사용해 실행 요청 전달                 |
| 데이터 포맷      | 주로 JSON, XML (사람이 읽기 쉬운 텍스트 기반)           | Protocol Buffers(Protobuf) 같은 바이너리 포맷 또는 JSON           |
| 결합도 및 계약    | 느슨한 결합 (인터페이스 변경에 비교적 유연)                 | 강한 결합 (.proto 등 엄격한 IDL 스키마 계약 필요)                      |
| HTTP 캐싱     | GET 요청에 대해 브라우저·CDN 기본 캐싱 활용 가능           | 메서드 구분이 없어 기본 HTTP 캐싱 적용이 어려움                           |
