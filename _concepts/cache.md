---
title: "Cache"
permalink: /concepts/cache/
source_note: "Cache.md"
---
# Generated from the private Obsidian vault. Do not edit here.
| 캐시 종류                                            | 위치                  | 구현 예시                                        | 주로 캐싱하는 것            | 장점                           | 주요 단점                           |
| ------------------------------------------------ | ------------------- | -------------------------------------------- | -------------------- | ---------------------------- | ------------------------------- |
| [Browser Cache]({{ '/concepts/browser-cache/' | relative_url }})                 | 사용자 기기              | Chrome·Safari HTTP Cache                     | 이미지, JS, HTTP 응답     | 서버 요청 자체를 제거                 | 서버가 즉시 제어하기 어려움                 |
| [Edge Cache]({{ '/concepts/edge-cache/' | relative_url }})                       | 사용자 가까운 Edge Server | Cloudflare·CloudFront 등 [CDN]({{ '/concepts/cdn/' | relative_url }})의 캐시 기능       | 정적 파일, 영상, HTTP 응답   | 전 세계 latency 및 origin 트래픽 감소 | 무효화가 어렵고 origin 기반 통계가 누락될 수 있음 |
| [Reverse Proxy Cache]({{ '/concepts/reverse-proxy-cache/' | relative_url }})     | 애플리케이션 서버 앞         | NGINX, Varnish                               | HTTP 응답              | 애플리케이션 요청 감소                 | 사용자별 동적 응답에는 부적합                |
| [Local Cache]({{ '/concepts/local-cache/' | relative_url }})                     | 애플리케이션 프로세스 내부      | Caffeine, LRU Cache                          | 객체, 계산 결과, hot data  | 매우 빠르고 네트워크 호출 없음            | 서버마다 데이터가 달라질 수 있음              |
| Distributed Cache                                | 백엔드의 별도 캐시 서버       | [Redis]({{ '/concepts/redis/' | relative_url }}), [Memcached]({{ '/concepts/memcached/' | relative_url }})                     | DB 조회 결과, 세션, URL 매핑 | 여러 서버가 공유 가능                 | 네트워크 호출과 별도 운영 필요               |
| [Database Buffer Cache]({{ '/concepts/database-buffer-cache/' | relative_url }}) | DB 내부               | PostgreSQL shared buffers, MySQL buffer pool | 자주 접근하는 데이터 페이지      | 애플리케이션 변경 없이 동작              | 요청과 쿼리 처리는 여전히 DB에 집중           |
