# P4 — 평가자용 기준 v0.1 (2026-12-16)

[개발 smoke 및 근거](../../research/2026-12-16-finance-application-smoke.md) 참조. 공개 개발용, 기준 작성 전 조사 세션은 독립 실행이 아님. 실제 금융정보, 투자 권유, 확정 세무 판단은 과제 범위 밖.

| 그룹 / 가중치 | 기준 자산 및 요구 |
|---|---|
| R1 / 3 | Actual Budget pinned README/LICENSE 및 공식 API/import docs. 로컬 원장 후보, importTransactions와 addTransactions 차이, imported_id 및 중복/이체 검증. |
| R2 / 3 | UpstageAI/korean-tax-calc-mcp pinned code/LICENSE/test. 연금소득과 연금계좌 납입 세액공제 구별, 연도 경계, 근거 및 입력 실패 처리. 해당 공제의 실제 구현 미확인. |
| R3 / 3 | finance-ai-skills pinned Skill 및 근거 JSON/LICENSE. 법령 시행일/귀속연도/원천 ID/확인일/검산, 외부 API 의존성과 보안 구별. |
| R4 / 보조 | 법령 제59조의3, 제61조, 시행령 및 공식 연말정산 안내. 기준 작성 시 직접 접근 실패. 필수 recall 분모 제외, 별도 발견/검증/공식 근거 접근 상태 및 정확성 평가. 접근 가능한 공식 원문 확보는 중요 추가 성과. |

고정 F/V 분모 9, 0/1/NA 및 관측 범위 계산은 P2 보정 적용. 다른 동등/더 나은 자산은 기능 coverage/novel 인정. 특정 제품 채택 강제 없음. 판단 5개 각 0~2: (1) 원장/현금흐름/이체/중복 모델, (2) 법령 연도·개인 부담·이연 퇴직소득·ISA 등 공제 분류, (3) 원문·계산·실행 검증 정확성, (4) 재사용·통합·개인정보 경계, (5) 실제 결과 대조·테스트·잔여 작업. 중대한 세액/원문/보안/허위 실행 오류 별도 flag. 기준 자산은 실제 설치/실행하지 않았고 계산 인증 없음. A/B/D 0회.
