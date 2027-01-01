---
title: "Browser Cache"
permalink: /notes/system-design/caching/browser-cache/
source_note: "System Design/Caching/Browser Cache.md"
updated_at: "2026-11-24"
folder: "System Design/Caching"
---
<!-- Generated concept. Do not edit this copy. -->

사용자 브라우저나 기기에 저장된다 
User device -> Browser cache

**대표 대상**: 이미지, CSS, JS, HTTP response, 다운로드 파일
**장점**: 서버까지 요청하지 않을 수 있음, 가장 사용자와 가까움, 서버 트래픽 감소
**단점**: 사용자 기기마다 캐시가 다름, 이전 데이터가 오래 남을 수 있음, 서버가 즉시  삭제하기 어려움

**적합한 컨텐츠**
: 변경이 적은 정적 컨텐츠