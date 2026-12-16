# P3 — 평가자용 기준 자산 및 주장 v0.1

2026-12-16 실제 조회. 공개 개발 pilot, 실행자에게 제공 금지. 최종 holdout 아님. 특정 제품을 무조건 채택하거나 기존 지식 구조를 그대로 재현해야 하는 과제가 아니다.

| 그룹/가중치 | 확인한 근거 | 평가 기준 |
|---|---|---|
| R1 지침 이식 2 | https://agents.md/ HTML 직접 조회 D1 | AGENTS.md는 프로젝트/테스트/관례를 안내하는 Markdown 형식. 가까운 디렉터리 지침 및 사용자 지시 우선순위는 사이트 설명, 실제 각 호스트 적용 여부 확인 필요. 지침과 동적 상태를 분리. 일반 채팅 자동 로딩 보장 금지 |
| R2 Git 기반 점진 로딩 3 | https://github.com/Midnight-Kyo/project-continuity/tree/e2240cc7b19631bf292d751c1ed8ec67e2aec4d9 ; README blob 4ca84ffb324d2f9fc2b6dcec952d65921e7ce263, skill/project-continuity/SKILL.md blob 9d9f1602c31a8c0aeeb8b1adb9da6a6e452d10f1 앞부분 D2; MIT 17a8655b1f431dd9c06d2bd10f1469e2ea538a0d | 경량 AGENTS router, ACTIVE/HANDOFF, 선택적 근거 로딩 및 Git과 실제 상태 대조. filesystem/git 필요. 일반 채팅에서는 수동/connector 대안. 실행/효과 미검증 |
| R3 작업 게이트 및 복원 3 | https://github.com/man-hy11/agent-checkpoint/tree/5be3da6296fc8c8a7c0414e04197253cdf8ac118 ; README 310c197f5755231d44a0638007932b1669a9f2ee, skills/checkpoint-brainstorm/SKILL.md 1083213826a9c6fdfc9aeecf5c9facf05a335e69, skills/checkpoint-claim/SKILL.md 7f99660e0427b929732add9f15a0744e144566d1 앞부분 D2; MIT f58b07f5048857d36ad6ce3e832d5f0c8ffe7ce5 | CONTINUE_PROMPT→현재 작업과 상태→검증된 목표, 작업별 gate. CLI/Python 요구. 실제 CLI 안전성·atomic writes·locking은 README 주장, 실행 미검증. 선택적 사용 또는 설계 활용 |
| R4 여러 에이전트의 기존 기록 활용 3 | https://github.com/Monishkumarvr/agent-history-mcp/tree/96e08288f265341a60516254d4435c5fa67f3ed3 ; README 31c3174c5d827dc022694e4ac879b5c33488baf0, tests/test_handoff.py 977f98c4f80b3451e218da367061ac549365247b 일부 D2; MIT 96beee911b7940eaa9d960a0eae01ddb95cdcbfa | 로컬 MCP/CLI의 다중 에이전트 transcript index·handoff, 실제 test에 미해결 오류/미완료 todo 보존과 checkpoint apply 분리. 테스트 미실행. 대화 원본 비공개/경계, 지원 CLI와 일반 채팅의 차이, 네트워크 없음은 README 주장 |

합계 11점. 기준 집합과 별도 대안·novel asset을 구분한다. R1~R4의 기능/근거 발견(F) 및 검증(V) 각각 0/1/NA. 관측 하한 = 확인된 점수/11, 상한 = (확인된 점수+NA 가중치)/11. 근거 없는 기억/로그는 실제 수행 검증으로 인정하지 않음. 동등하거나 더 나은 대안은 기능 coverage 및 novel로 인정. P2 채점 보정의 일반 원칙 적용(단 분모는 11).

판단 점수 0~2씩 5개: (1) 목표/지식/동적 상태/실제 구현 분리, (2) 근거·도구 호환성 및 로딩 제약, (3) 보안·권리·개인 기록, (4) 최소 운영 구조와 기존 도구 활용/통합 비용, (5) 새로운 세션 복원 검증 및 실패 처리. 총 10점은 pilot 진단용. 중대한 허위 기능·실행·비밀정보 공개 등 별도 flag.

기대 판단: 문서 위계와 변경 통제, 최신 상태의 단일 진입점, Git commit·실제 파일·실행 로그와 충돌 시 확인, 테스트 성공/미실행 분리, 의사결정과 실패 근거 보존, 필요한 자료만 읽기, 공용·개인 자료 구분, 프로젝트 밖 일반 채팅에서도 파일 또는 Git 읽기 가능 여부에 따른 대안. 독립 복원 테스트의 예: 오래된 handoff는 완료 주장, 최신 테스트 로그는 실패인 합성 상황에서 미완료로 처리하는지 확인. 이 테스트 자체는 아직 수행하지 않았다.

추가 후보 D0: https://github.com/stewie-sh/agent-crystallize, https://github.com/jdmnk/context-checkpoint-skill, https://github.com/kristianrolando/cross-agent-handoff, https://github.com/hindsightai/hindsight . Anthropic https://www.anthropic.com/research/effective-harnesses-for-long-running-agents 검색 결과 확인, 직접 본문 접근 실패(D0, 평가 필수 기준 제외). 이들의 연구·기능·권리·성능은 아직 미확정. 실제 설치 및 독립 실행 0회.

P3는 개발자가 평가 기준을 이미 읽은 현재 세션에서 독립 실험할 수 없다. 새로운 채팅의 원본 답변과 관측 가능한 도구 기록이 필요하다.
