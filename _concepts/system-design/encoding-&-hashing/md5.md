---
title: "MD5"
permalink: /notes/system-design/encoding-&-hashing/md5/
source_note: "System Design/Encoding & Hashing/MD5.md"
updated_at: "2026-11-16"
folder: "System Design/Encoding & Hashing"
---
<!-- Generated concept. Do not edit this copy. -->

- 출력 길이: 128비트 (16진수 문자열로 표현하면 32자리)  
    
- 특징:  
    연산 속도가 매우 빠르고 구현이 단순합니다.  
    보안 취약점(충돌 발견): 서로 다른 두 입력값이 우연히 같은 해시값을 만들어내는 해시 충돌(Hash Collision)을 인위적으로 일으킬 수 있다는 사실이 2004년에 증명되었습니다. 따라서 비밀번호 암호화나 보안 인증 용도로는 완전히 퇴출되었습니다.  
    
- 현재 용도: 보안이 필요 없는 영역, 예를 들어 파일 무결성 검사(체크섬)나 캐시 키 생성, 혹은 URL 단축기에서 긴 URL을 짧게 줄이기 위한 1차 재료로 가볍게 쓰입니다.