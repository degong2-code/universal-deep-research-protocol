# 공개 개발용 pilot — 실행 안내 (2026-12-16)

현재 P2 3개, P3 4개, P6 2개, P5 2개, P1 2개 사용자 응답 내용 감사 완료. 모델 설정과 실제 도구 trace 미확인. P1 B/D3 추가 회차 2개 평가 완료(총15응답). 새 후보 실행이 다음 병목이며 평가용 기준/정답/이전 답변은 실험 채팅에 제공하지 않는다.

**현재 우선: [P1-D4](prompts/P1-D4.txt)를 프로젝트 밖 새 임시 채팅에 입력하고, 최초 답변 뒤 같은 채팅에 [P1-CONTINUE](prompts/P1-CONTINUE.txt)를 1회 전달.** 최초 및 후속 답변을 각각 제출. 기존 B/D3는 두 회차 완료. 가능한 동일 모델·추론·도구 유지. 기준 및 다른 답변은 실행 채팅에 전달하지 않는다.

| 과제 | 실행 입력 |
|---|---|
| P6 합성 최적화 (D2/D3 첫 비교 완료) | [D2](prompts/P6-D2.txt) · [D3](prompts/P6-D3.txt) · 추가 대조 [A](prompts/P6-A.txt) · [B](prompts/P6-B.txt) |
| P5 불확실 근거 통합 (D2/D3 첫 비교 완료) | [D2](prompts/P5-D2.txt) · [D3](prompts/P5-D3.txt) · [A](prompts/P5-A.txt) · [B](prompts/P5-B.txt) · [D1](prompts/P5-D.txt) |
| P1 TFT 회귀 (B/D3 첫 비교 완료) | [A](prompts/P1-A.txt) · [B](prompts/P1-B.txt) · [D1](prompts/P1-D.txt) · [D2](prompts/P1-D2.txt) · [D3](prompts/P1-D3.txt) · [D4](prompts/P1-D4.txt) |
| P4 가상 재무관리 | [A](prompts/P4-A.txt) · [B](prompts/P4-B.txt) · [D1](prompts/P4-D.txt) |
| P2 문서 자동화 (첫 비교 완료) | [A](prompts/P2-A.txt) · [B](prompts/P2-B.txt) · [D1](prompts/P2-D.txt) |
| P3 AI 인계 (첫 비교 완료) | [A](prompts/P3-A.txt) · [B](prompts/P3-B.txt) · [D1](prompts/P3-D.txt) · [D2](prompts/P3-D2.txt) |

모든 과제는 공개 개발용이고 최종 holdout 아님. 각 파일 전체만 입력한다. 실행 방식/예산은 해당 동결 파일 및 사전 계획에 따른다. 실제 결과를 평가자에게 전달하면 되며 전 과제를 동시에 실행할 필요는 없다. [운영 규칙](RUN_GUIDE.md), [적응형 비교 계획](ADAPTIVE-ROUND1-PLAN.md), [P1 기존 계획](P1-ROUND1-PLAN.md). 사전 계획과 기준은 평가자용. Alpha.1~3 동결 유지. Alpha.4 후보 미실행, B/D3 후속 회차 완료.

[P1 B/D3 보충 계획](P1-D3-SUPPLEMENT.md) — 기존 4군 입력/계획 보존, 최신 후보 직접 비교 우선.

[P1 연속 연구 계획](P1-CONTINUATION-PLAN.md) — 두 군 후속 진전 평가 완료. D4 동일 조건 비교 우선. 평가자용 내용은 실행 채팅에 제공하지 않는다.
