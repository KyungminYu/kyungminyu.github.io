---
title: "CDN"
permalink: /notes/system-design/caching/cdn/
source_note: "System Design/Caching/CDN.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

CDN(Content Delivery Network)은 전 세계 여러 지역에 배치된 서버 네트워크이다.

User -> 가까운 CDN 서버 -> Original Server

CDN의 역할은 사용자의 요청을 가까운 서버로 보내고, 콘텐츠 전달 속도를 높이며, 원본서버의 트래픽을 줄이는 것이다.

EX) Cloudfare, CloudFront, Fastly, Akamai 등이 CDN 서비스이다.

CDN이 지원하는 기능
- Caching
- Request Routing
- TLS 처리
- DDos 방어
- WAF
- 트래픽 제한
- Edge computing