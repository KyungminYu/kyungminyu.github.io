---
title: "REST"
permalink: /notes/system-design/apis-&-networking/rest/
source_note: "System Design/APIs & Networking/REST.md"
updated_at: "2026-11-24"
folder: "System Design/APIs & Networking"
---
<!-- Generated concept. Do not edit this copy. -->

REST(Representational State Transfer)는 웹의 장점을 최대한 활용하기 위해 만들어진 아키텍처 스타일(설계원칙)이다. 특정 기술이나 라이브러리가 아니라 "웹상의 모든 자원에  고유한 주소를 부여하고 HTTP 표준 메서드 만으로 데이터를 주고 받자는 약속"

- **REST의 3가지 요소**
   - 자원(Resource) -> URL
	   - 서버가 관리하는 모든 데이터(사용자, 게시글, 주문 등)를 '자원'으로 본다
	   - 각 자원은 고유란 URI를 가지며, 행위(동사)가 아닌 명사로 표현한다.(ex, /users, /orders/123)
   - 행위(Verb) -> HTTP Method
	   - 자원에 대해 어떤 작업을 할지는 URI가 아니라 HTTP Method로 표현
	   - POST(생성), GET(조회), PUT/PATCH(수정), DELETE(삭제)를 명확히 구분해 사용
   - 표현(Representation) -> JSON, XML 등
	   - 클라이언트와 서버가 자원의 상태를 주고받을 때 사용하는 데이터 포멧
	   - 요즘은 가볍고 읽기쉬운 JSON을 사실상의 표준으로 사용
	     
- **REST 설계 예시**    
  
| 동작 (CRUD)      | HTTP 메서드 | URI           | 설명                         |
| -------------- | -------- | ------------- | -------------------------- |
| 생성 (Create)    | POST     | /api/users    | 새로운 사용자 데이터를 서버에 등록        |
| 조회 (Read)      | GET      | /api/users/42 | ID가 42번인 사용자 정보 조회         |
| 전체 수정 (Update) | PUT      | /api/users/42 | 42번 사용자의 정보를 통째로 교체        |
| 일부 수정 (Update) | PATCH    | /api/users/42 | 42번 사용자의 일부 필드(예: 닉네임)만 수정 |
| 삭제 (Delete)    | DELETE   | /api/users/42 | 42번 사용자 데이터 삭제             |
REST는 URL 주소에 동작이 들어가면 안된다.
REST의 특징
- Stateless: 서버는 클라이언트의 이전 요청 상태를 기억하지 않는다. -> 클라이언트가 요청보낼 때 필요한 정보를 모두 답아 보내야 한다(책임이 클라이언트에게 있음) -> 서버를 여러대로 늘리기 쉬움(Scale out)
- Cacheable: HTTP를 그대로 쓰기때문에 브라우저나 [CDN](/notes/system-design/caching/cdn/)의 기존 캐싱 기능을 별도 구현없이 사용할 수있음
- Uniform Interface: 어떤 언어나, 어떤 기기에서 호출하단 HTTP 표준 규격만 따르면 동일하게 동작한다. 서버와 클라이언트가 서로의 내부 구현을 잘 몰라도 독립적인 개발 가능
  
장단점
- 장점
	- 직관적이고 배우기 쉬움: URL과 HTTP 메서드만 보면 어떤 기능인지 바로 추측가능 때문에 외부 공개 API에 최적
	- 웹 인프라 호환성: 방화벽, 프록시, 캐시서버, 브라우저 개발자 도구 등 기존 웹 생태계의 도구를 그대로 쓸 수 있음
- 단점
	- 행위 중심 작업 표현의 어색함: 단순 CRUD가 아니라, 복잡한 비즈니스 액션을 명사와 4~5개의 HTTP메서드만으로 억지로 끼워맞추면 설계가 부자연스러워짐
	- 성능 오버헤드: 텍스트 기반인 JSON을 매번 직렬/역직렬화 해야하고, HTTP 헤더 크기가 커서 초당 수십만건씩 통신하는 마이크로 서비스간에는 비효율이 발생한다.