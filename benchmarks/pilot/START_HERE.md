# 공개 개발용 pilot — 실행 안내 (2026-12-16)

현재 P2 3개, P3 4개, P6 2개, P5 2개, P1 2개 사용자 응답 내용 감사 완료. 모델 설정과 실제 도구 trace 미확인. 새 과제 실행이 다음 병목이며 평가용 기준/정답/이전 답변은 실험 채팅에 제공하지 않는다.

**현재 우선: 원래 P1-B와 P1-D3 채팅에 [동일 후속 입력](prompts/P1-CONTINUE.txt)을 각 1회 전달.** 이번에는 새 채팅을 만들지 않는다. 원래 임시 채팅을 재개할 수 없다면 이전 답변을 전달한 새 채팅을 replay로 별도 표시한다. 모델·추론·도구 조건을 맞춘다. 신규 독립 실험은 프로젝트 밖 별도 임시 채팅에서 수행한다. 원문 답변 전체 및 확인 가능한 환경 기록을 평가 채팅으로 전달. 실제 조회 로그가 없으면 NA.

| 과제 | 실행 입력 |
|---|---|
| P6 합성 최적화 (D2/D3 첫 비교 완료) | [D2](prompts/P6-D2.txt) · [D3](prompts/P6-D3.txt) · 추가 대조 [A](prompts/P6-A.txt) · [B](prompts/P6-B.txt) |
| P5 불확실 근거 통합 (D2/D3 첫 비교 완료) | [D2](prompts/P5-D2.txt) · [D3](prompts/P5-D3.txt) · [A](prompts/P5-A.txt) · [B](prompts/P5-B.txt) · [D1](prompts/P5-D.txt) |
| P1 TFT 회귀 (B/D3 첫 비교 완료) | [A](prompts/P1-A.txt) · [B](prompts/P1-B.txt) · [D1](prompts/P1-D.txt) · [D2](prompts/P1-D2.txt) · [D3](prompts/P1-D3.txt) · [D4](prompts/P1-D4.txt) |
| P4 가상 재무관리 | [A](prompts/P4-A.txt) · [B](prompts/P4-B.txt) · [D1](prompts/P4-D.txt) |
| P2 문서 자동화 (첫 비교 완료) | [A](prompts/P2-A.txt) · [B](prompts/P2-B.txt) · [D1](prompts/P2-D.txt) |
| P3 AI 인계 (첫 비교 완료) | [A](prompts/P3-A.txt) · [B](prompts/P3-B.txt) · [D1](prompts/P3-D.txt) · [D2](prompts/P3-D2.txt) |

모든 과제는 공개 개발용이고 최종 holdout 아님. 각 파일 전체만 입력한다. 실행 방식/예산은 해당 동결 파일 및 사전 계획에 따른다. 실제 결과를 평가자에게 전달하면 되며 전 과제를 동시에 실행할 필요는 없다. [운영 규칙](RUN_GUIDE.md), [적응형 비교 계획](ADAPTIVE-ROUND1-PLAN.md), [P1 기존 계획](P1-ROUND1-PLAN.md). 사전 계획과 기준은 평가자용. Alpha.1~3 동결 유지. Alpha.4 후보 미실행, 후속 회차 미실행.

[P1 B/D3 보충 계획](P1-D3-SUPPLEMENT.md) — 기존 4군 입력/계획 보존, 최신 후보 직접 비교 우선.

[P1 연속 연구 계획](P1-CONTINUATION-PLAN.md) — 첫 회차 평가 유지, 같은 두 군의 실제 후속 진전 검증 우선. 평가자용 내용은 실행 채팅에 제공하지 않는다.
