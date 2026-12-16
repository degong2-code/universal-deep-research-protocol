# 공개 개발용 pilot — 실행 안내 (2026-12-16)

현재 P2 5개, P3 4개, P6 2개, P5 2개, P1 6개(3군×2회차), P4 2개, P7-N 3개, 총24응답 내용 감사 완료. 모델 설정과 실제 도구 trace 미확인. 평가용 기준/정답/이전 답변은 실험 채팅에 제공하지 않는다.

**P7-N 자연 사용 첫 비교 완료: [결과](P7-N-FIRST-RUN.md).** 기존 실행 안내(보존): [A](prompts/P7-N-A.txt) 그대로, [B](prompts/P7-N-B.txt) 그대로, D4는 A와 같은 메시지 + [Alpha.4 원본](../../protocol/candidates/UDRP-alpha.4.md)을 UDRP.md로 첨부. 각 별도 임시 채팅, 동일 모델/설정. 첫 답변 3개 제출 및 평가 완료, 재제출 불필요. 평가자용 [사전 계획](P7-N-PLAN.md) 및 reference는 실행 채팅에 전달하지 않는다. 기존 통제 입력과 후보 유지.

**현재 다음 작업: P7-N-Cmp 보충 비교 1회.** 새 임시 채팅에서 [A 입력](prompts/P7-N-A.txt) 그대로 + [고정 경량 방법론 파일](../../protocol/candidates/UDRP-Cmp.md) 첨부. 첫 응답 1개만 제출. 기존 A/B/D4 재실행 금지. [사전 계획](P7-N-Cmp-PLAN.md)은 평가자용이며 실행 채팅에 전달하지 않는다.

| 과제 | 실행 입력 |
|---|---|
| P6 합성 최적화 (D2/D3 첫 비교 완료) | [D2](prompts/P6-D2.txt) · [D3](prompts/P6-D3.txt) · 추가 대조 [A](prompts/P6-A.txt) · [B](prompts/P6-B.txt) |
| P5 불확실 근거 통합 (D2/D3 첫 비교 완료) | [D2](prompts/P5-D2.txt) · [D3](prompts/P5-D3.txt) · [A](prompts/P5-A.txt) · [B](prompts/P5-B.txt) · [D1](prompts/P5-D.txt) |
| P1 TFT 회귀 (B/D3/D4 두 회차 완료) | [A](prompts/P1-A.txt) · [B](prompts/P1-B.txt) · [D1](prompts/P1-D.txt) · [D2](prompts/P1-D2.txt) · [D3](prompts/P1-D3.txt) · [D4](prompts/P1-D4.txt) |
| P4 가상 재무관리 (B/D4 완료) | [A](prompts/P4-A.txt) · [B](prompts/P4-B.txt) · [D1](prompts/P4-D.txt) · [D4](prompts/P4-D4.txt) |
| P2 문서 자동화 (Cmp/D4 완료) | [A](prompts/P2-A.txt) · [B](prompts/P2-B.txt) · [D1](prompts/P2-D.txt) · [Cmp](prompts/P2-Cmp.txt) · [D4](prompts/P2-D4.txt) |
| P3 AI 인계 (첫 비교 완료) | [A](prompts/P3-A.txt) · [B](prompts/P3-B.txt) · [D1](prompts/P3-D.txt) · [D2](prompts/P3-D2.txt) |

모든 과제는 공개 개발용이고 최종 holdout 아님. 각 파일 전체만 입력한다. 실행 방식/예산은 해당 동결 파일 및 사전 계획에 따른다. 실제 결과를 평가자에게 전달하면 되며 전 과제를 동시에 실행할 필요는 없다. [운영 규칙](RUN_GUIDE.md), [적응형 비교 계획](ADAPTIVE-ROUND1-PLAN.md), [P1 기존 계획](P1-ROUND1-PLAN.md). 사전 계획과 기준은 평가자용. Alpha.1~4 동결 유지. P1-D4 첫/후속 비교 완료.

[P1 B/D3 보충 계획](P1-D3-SUPPLEMENT.md) — 기존 4군 입력/계획 보존, 최신 후보 직접 비교 우선.

[P1 연속 연구 계획](P1-CONTINUATION-PLAN.md) — 세 군 두 회차 평가 완료. 평가자용 내용은 실행 채팅에 제공하지 않는다.

[P4 B/D4 보충 계획](P4-D4-PLAN.md) — 기존 기준 보존, 전이 검증 우선. 평가자용.

[P2 압축 지시 대조 계획](P2-COMPACT-COMPARISON-PLAN.md) — 내부 강한 대조군, 기존 기준 보존. 평가자용.

[입력 동일성 검사 및 평가자용 합성 반례](../../research/2026-12-16-dogfooding-06.md) — 실행 채팅에는 전달하지 않는다. 입력 변경 없음. Cmp/D4 응답 수신·평가 완료.

[P2 Cmp/D4 결과](P2-COMPACT-COMPARISON-RESULT.md) — 평가자용. 21개 제출 응답, 동결 점수 유지, 최종 후보 미선정.
