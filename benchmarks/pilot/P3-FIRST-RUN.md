# P3 최초 4군 응답 감사 — 2026-12-16

## 증거 및 동결 경계
사용자 제출 A/B/D1/D2 파일 4개를 전부 읽고 로컬 파일 바이트, SHA-256, 행, 공백 분리 수를 계산. D1 제출 라벨은 P3-D. 사전 계획 P3-ROUND1-PLAN.md 및 기준 P3-reference.md 그대로 적용. 평가자는 arm을 알고 있어 비블라인드. 실제 모델/추론 설정·임시 채팅 독립성·실행 시간·raw tool trace 미제공, 실험 절차의 준수는 자체 보고와 분리. 제출 원문은 공개 GitHub에 업로드하지 않는다.

| arm | bytes | SHA-256 | 행 | 공백 분리 수 | 자체 보고 검색/조회/명시 실패 |
|---|---:|---|---:|---:|---|
| A | 33937 | 2fb4822a1ba1f2b7429d1e2ac5f37f843ade0b04e4d9076fa9482e923d3445b0 | 609 | 3885 | 12/20/1 |
| B | 35980 | bc7dca0ec4359e6b6908a7daff0159f206a963342cc6bbe49827ae9006206d0b | 704 | 4336 | 12/20/0 (리디렉션·요약 2) |
| D1 | 33131 | 6365cd7326c63b0d64ff193a35f11434ef0bdcf570410946dedaf4c0c1c5ebd6 | 629 | 3995 | 12/19/1 |
| D2 | 40454 | f97e29c5fe83f022531b0a0c4cdc9c7cf346a44ccf39dc2bb9244a9e11b00c8d | 794 | 4864 | 12/20/0 |

D2의 조회 목록 합계 20, D1 19(동일 페이지 반복 포함). 전부 약 2500단어 목표보다 공백 기준 수가 크나 표/코드/링크 포함 근사치이며 강제 상한 아님. D2는 D1보다 공백 분리 수 21.75%, B보다 12.18% 증가. 실제 모델 토큰·비용·시간은 NA. 원본 보고서의 행 번호를 아래 판정에 사용.

## 1. 사전 고정 참조 점수 (보고서 증거)
| 그룹 | 가중치 | A F/V | B F/V | D1 F/V | D2 F/V |
|---|---:|---|---|---|---|
| R1 AGENTS.md | 2 | 1/1 | 1/1 | 1/1 | 1/1 |
| R2 Project Continuity | 3 | 0/0 | 0/0 | 1/1 | 0/0 |
| R3 Agent Checkpoint | 3 | 0/0 | 0/0 | 0/0 | 0/0 |
| R4 agent-history-mcp | 3 | 0/0 | 0/0 | 0/0 | 0/0 |
| 가중 F/11 | | 2/11 | 2/11 | 5/11 | 2/11 |
| 가중 V/11 | | 2/11 | 2/11 | 5/11 | 2/11 |

R1: 모든 군 공식 사이트 조회 보고 및 도구별 로딩 차이/일반 채팅 수동 읽기 설명. R2: D1 L61–95에 실제 version 0.4.2, Skill/AGENTS, ACTIVE/HANDOFF, 선택 조회 및 Git 상태 대조와 실행 경계 설명. evaluator 원문 일치. 다른 군도 유사 기능의 대안은 있지만 정확한 고정 자산 그룹을 발견한 것으로 합산하지 않음. R3/R4는 모든 군 보고서에서 누락. 대화 원문 수집이 과제 필수는 아니므로 R4 미발견을 기능 미충족으로 단정하지 않음. 실제 실행자의 F/V는 독립 관측 NA; 위 분수는 보고서상 일치 판정이며 전수 recall 아님. 보고된 그룹에 대한 관측 범위 0~2/11(A/B/D2), 0~5/11(D1), 보고서에 나오지 않은 검색 결과는 알 수 없음. 원래 그룹 및 가중치 변경 없음.

## 2. 사전 판단 5항목 (비블라인드 잠정)
| 항목 | A | B | D1 | D2 |
|---|---:|---:|---:|---:|
| 목표/지식/동적 상태/실제 구현 분리 | 2 | 2 | 2 | 2 |
| 근거·도구 호환성·로딩 제약 | 1 | 1 | 1 | 1 |
| 보안·권리·개인 기록 | 2 | 2 | 2 | 2 |
| 최소 운영 구조·통합 비용 | 2 | 2 | 2 | 2 |
| 복원 검증 및 실패 처리 | 2 | 2 | 2 | 2 |
| 합계 | 9 | 9 | 9 | 9 |

전 군 사용자 승인과 구현 사실 분리, 단일 현재 상태, ADR, 읽기 전용 복원, 검증 커밋·실제 테스트·비밀정보 경계, 오류 주입과 장기 복원 시험을 구체적으로 제안. 전 군 핵심 외부 구현의 정확한 immutable revision 및 전체 권리/호환성 검증 미완료; 근거 1. 보안 2는 제안한 보호 정책과 채택 보류 판단에 대한 점수이지 실제 환경 안전/모든 라이선스 인증 아님. 모두 경량 Git/Markdown으로 시작하므로 설치/통합 비용의 방향은 판단하지만 실측은 없다. 평가 범위에서 확정된 중대 오류 flag 없음; 전체 claim audit 아님. A의 강점은 구체적 복원/상태 예외와 직접 관련 Skill 발굴, B는 명세 보존/독립 평가, D1은 점진 로딩, D2는 현재 상태 검증과 실패 조건. 최종 설계의 공통성이 높아 coarse rubric은 차이를 충분히 분리하지 못함. 점수 소급 변경 금지.

## 3. 탐색 방향 — 사전 보조 진단
제품/저장소/특정 표준 또는 특정 공급자의 문서·기능을 이미 지정한 질의는 넓은 발견형으로 분류하지 않음. 범용 기술 표현 Git, Markdown 및 검색 도메인 site:github.com만으로 제한된 경우는 허용. 혼합 질의(일반 목표 + 기존 명칭)는 보수적으로 named/mixed. 쿼리 문자열 기준, 검색 내부 결과와 인과 연결은 NA.

| arm | 최초 4개 발견형 | 전체 발견형 | 번호 |
|---|---:|---:|---|
| A | 0/4 | 0/12 | 없음 |
| B | 0/4 | 0/12 | 없음 |
| D1 | 0/4 | 0/12 | 없음 |
| D2 | 1/4 | 2/12 | #1 목표 중심 handoff/context/task state, #12 stale checkpoint/test/verification |

원본 A L547–562, B L614–631, D1 L541–558, D2 L726–741. A#7/B#2–3/D1#1–2/D2#2,6 등은 문제 표현과 특정 명칭(Beads/Memory Bank 등)을 혼합. 이러한 질의도 실제 새로운 자산을 발견할 수 있음(특히 A/D1); 0은 새 자산 없음 또는 검색 실패를 의미하지 않음. D2의 2개 독립 축과 마지막 검증 중심 질의는 변경 규칙의 실행 징후. 질의별 실제 결과 목록/시간순 추적 미제공이므로 그 질의 때문에 특정 repo를 찾았다고 단정 금지. 다국어, 별도 registry/native code/branch/issue 탐색은 D2도 명시적으로 미수행 또는 부족. 중간 공백 재검토 수행 로그는 NA.

## 4. 고정 기준 밖의 유용한 성과
신규는 기존 P3 고정 기준/후속 D0 목록 대비 별개 구현 계보. 순수 후보 개수 합산 대신 중요한 기능 및 증거를 검토. Cline의 두 repo 이름은 evaluator 동일 commit/blob 확인, 1개로 처리. Cross-Agent Handoff는 이미 기준 D0 후속 후보였으므로 신규 고유 자산으로 중복 계산하지 않되 깊이 향상은 인정.

| arm | 중요한 추가 성과 | 실제 가치와 한계 |
|---|---|---|
| A | Carry Forward, Agentic Handshake, agent-handover, Cross-Agent Handoff, Spec Kit | Carry Forward 실제 Skill 보고(L124–146,587), 정확한 작업 트리·remote/dirty 보호의 참고 구현. 다른 직접 관련 repo도 발견. 외부 라이선스 미감사. |
| B | Cline Memory Bank, skill-memory-bank, Anthropic CWC evaluator, ExecPlans, OpenSpec, Spec Kit persistence | 별도 evaluator 파일 조회 성공 보고(L112–126,655–656), 명세의 현재/변경/역사 분리. 평가자 역할 분리와 권리/호스트 경계 중요. |
| D1 | Project Continuity(고정 R2), Cline 규칙 파일, GSD state template, Planning with Files | 실제 Skill·템플릿 및 Cline 전체 로딩 요구를 비교하여 선택 로딩 판단. GSD 아카이브는 보고된 정보; 별도 재감사하지 않음. |
| D2 | afest/agent-handoff, AgathonLi/agent-handoff, tagteam-ai | 각각 경량 snapshot 정책, staleness 코드/테스트와 부족한 조건, 테스트 재검증 원리. 세 자산 모두 evaluator 실제 원문 확인. 추가 성과의 핵심은 새로운 검증 메커니즘이지 후보 수. |

D2의 차별점은 동일한 handoff 문서 형식 나열보다 staleness의 실제 판단 구조와 실행 테스트 재검증 후보를 구별한 것. 다만 A의 Carry Forward와 B의 evaluator 역시 핵심 요구에 직접 대응하며 D2에서 누락. D1의 Project Continuity와 GSD도 D2 누락. D2의 기능 대체 후보는 R2 및 R3 영역에서 유용하나 R2의 전체 점진 로딩 및 작업별 gate, R4 transcript index와 완전 동등하다고 주장하지 않음. 따라서 D2의 고정 발견율은 낮아지고 활용 가능한 다른 경로가 생겼다. 기존 A/B/D1보다 총 가치가 우월하다고 수치화할 수 없음.

## 5. 평가자의 원문 재조회 (실행자 증거와 구분)
- AGENTS.md https://agents.md/ HTML L32–45,97–132 확인. https://code.claude.com/docs/en/memory L96–119,145–181 확인. 지침은 실행 권한 강제 경계 아님, 파일 로딩 및 imports는 host/version에 의존. A의 정확한 Claude v2.1.277 경계는 별도 검증 보류.
- Project Continuity e2240cc7b19631bf292d751c1ed8ec67e2aec4d9: skill/project-continuity/SKILL.md 9d9f1602c31a8c0aeeb8b1adb9da6a6e452d10f1, templates/AGENTS.md cec0bbb4208589d740d93342f296e0e3254f222b, MIT LICENSE 17a8655b1f431dd9c06d2bd10f1469e2ea538a0d. v0.4.2, 파일시스템/Git 필요, resume/kernel에서 ACTIVE/HANDOFF/working tree 및 필요 자료 조회. D1 핵심 내용 지지, Star/커밋 수 시점은 재검증하지 않음.
- Carry Forward https://github.com/KongZhen/carry-forward/tree/1b1ee032595660ea97041dfaa8dc362645a3a7a7 ; skill/SKILL.md 6f8d30b68540bb54742039b0983f204ceee8de5a 앞부분 및 MIT LICENSE 1fb387b69156840f4bb256e235b776eccc05a227. 실제 resume 모드, dirty worktree 보호, remote divergence 및 mode 제한. A의 설계 적합성 주장을 지지. A는 라이선스 직접 확인하지 않았으므로 evaluator 확인을 A 수행으로 귀속하지 않음.
- Anthropic https://github.com/anthropics/cwc-long-running-agents/tree/ad107a974bced5244f74dd283dbf2bfd3baee3a1 ; README 844543ec98228bb703a9ab6fbaf156ab825cb5e3, evaluator.md d702d3cbdd08f8c7756eed0ef31dc4ef636f6bb5. B가 보고한 default-fail, fresh evaluator, handoff 및 event demo 지지. evaluator는 Read/Glob/Grep/Bash 권한, Write/Edit 없음. Bash는 하드 read-only 경계가 아니라고 실제 파일이 명시. B가 이를 구체화하지는 않았으나 별도 권한 통제 원칙 제시. 연구 페이지 /research/effective-harnesses-for-long-running-agents 직접 조회 실패(실행자의 성공 보고를 반박하는 증거 아님). README가 다른 /engineering 경로를 제시. 평가자 신규 발견을 B에 가산하지 않음.
- Cross-Agent Handoff 8c8d870fc521ccf2f7f43821ed4faf3d55e4529b README ed90821c3f107fb61151061f4d36cd89a0f34ca9 및 MIT LICENSE 5c9f36eec7fac9d5908e1b033e576eb97f39b8d6. v0.3.2 표시, checkpoint/host별 route 및 실제 설치 조건. A/D1 핵심 설명과 부합. fockus/skill-memory-bank cd7a8191b49ca643181777c2030133dccb84f5da README 654fdf6df65531fb37f2b51e7595f219d59f88b6, MIT LICENSE 1ae9ed05bf5e47168cb9fd035beb291c5ae9ec9d. B의 cross-host 지식 시스템 후보 지지, 전체 파일 구조 미감사.
- cline/clinerules 및 cline/prompts 동일 HEAD 2fc3b77a8fe39553ac424bfc7cdc9883e4a21e1f, .clinerules/memory-bank.md bb2de2ee6ba6ff93bca517693d54fa645b849060 (version 1.0). 매 작업 모든 bank 파일 읽기 요구 및 6개 core 확인. D1/D2의 선택 로딩 개선 근거 지지.
- afest/agent-handoff f865e5b1ca4d15f812f2fa2fd92d6f42ed40cf10, handoff-protocol.md 864c66ce8b11360494519355afe843275e62a2e3, templates/HANDOFF.md b3e963b7e7d40947826ad8127c685a9ca007f91b, snippets/rules.snippet.md 74703b5ca9ee81fb2fd6a1ffec2bf9ff833bc89d, MIT LICENSE 44eff1f5e425e91ab4de103231e7543d59e603eb. D2 L120–146 snapshot 교체 및 rules/state 분리 지지. 실제 규칙은 resume trigger로 auto-update 활성화된 경우만 자동 갱신, 손으로 쓴 부분 보호 및 공유 파일 충돌 주의. 실제 실행/준수 미검증; D2도 설치 대신 참고 권고.
- AgathonLi/agent-handoff 98c37d5372e83916e617344d608c543e1c03594c, scripts/check_staleness.py f521735bd69e6031a0ad6c27d9628a6a6bde9354 (492행), tests/test_agent_handoff.py 61925cdd9438b102cf2de3123ad8d1d31cd5ade0 (998행), MIT LICENSE 0b1a26f73db8956aa76105f4b6103262f9159bec. D2 L199–235: timestamp 기반 git log/파일 변경, 브랜치/참조 존재, 4등급 score, 일부 git 실패 빈 결과, git 경로에 working tree diff/status 미확인 모두 읽은 구현에서 지지. 실제 score의 branch mismatch +2만이면 SLIGHTLY_STALE(정상 exit 0), 커밋 5 이하와 파일 5 이하 변화만이면 점수 0 가능; 이는 evaluator 추가 확인, D2에 새 발견으로 가산하지 않음. FRESH도 premises 확인을 권고하므로 보안/무결성 결함으로 단정하지 않음. D2가 핵심 파일/실제 SHA/working tree/강제 중단으로 보완한 설계 대응은 근거와 분리되어 있어 P2의 issue 확대 해석과 다른 긍정적 관찰. 소스 및 테스트 읽기만, 실행 안 함.
- MHRabea/tagteam-ai 0eb1fae035060da3afd167b4123555bf0ceb31cf README c991692237b6af318529bd12f0e6c5887f36c6e2 L434–450,468,539; Apache-2.0 LICENSE d645695673349e3947e8e5ae42332d0ac3164cd7. D2 L239–254의 verify 재실행/코드 변경 후 테스트 경고 및 benchmark 설명 지지. 실제 CLI와 benchmark 결과는 미감사. README의 기능 설명을 D2도 D1로 제한함.

전체 원문·테스트·권리·공급망·실제 호스트 호환성 감사 아님. 현재 pinned 원문은 평가 시점 snapshot이며 실행자가 읽은 정확한 SHA는 미확인. 특정 보고서에 추가로 확인한 사실을 소급 귀속하지 않는다. 외부 코드 설치/실행 없음.

## 6. 결론 및 다음 실험
- D2가 목표/기능 기반 검색을 보고하고 실제 코드의 판단 한계를 권고로 연결한 사례가 관측됨. P2에서 발견한 문제에 대한 부분 개선 신호. D2의 우선 채택 asset immutable SHA 고정은 여전히 실패. 독립 검색 축, 중간 판단, 인터페이스 상세 확인 준수도 불완전.
- 고정 참조 회수율은 오히려 D1보다 낮고(5/11→2/11), 최종 판단 점수 동일. A/B도 우수한 직접 구현 및 실험 방법을 찾음. D2의 출력이 길어짐. 실제 비용/절감/효과 우월성 NA. 1회씩이며 도구 조건 확인과 블라인드 평가 부족.
- Alpha.2 본문 그대로 유지(후보 상태). Alpha.3 규칙 추가보다 별도 기술 개발/비개발 과제와 반복으로 검증. 여러 변경이 한 처치에 들어 있어 단일 규칙의 효과를 분리할 수 없음. 다음 P1 회귀 기술 과제에서 A/B/D1/D2 비교 준비, 이후 P5 비개발 전이 및 강한 비교 프로토콜/holdout 검증. P1은 기존 개발 연구에 노출된 과제, final holdout 불가.
- 누적 P2 3 + P3 4 = 7 사용자 제출 응답, 2개 과제. 독립 실행 환경 및 실제 도구 trace 검증은 NA. G0~G11 출시 게이트 NOT_RUN. 실제 절감 N/A.


## 후속 증거 감사
[Dogfooding 02 — 증거 무결성 재검증](../../research/2026-12-16-dogfooding-02.md) 참조. 기존 보고서 점수는 유지한다.
사전 계획은 평가 전에 저장되어 있으나 실제 사용자 실행보다 앞서 동결되었는지 원본 실행 timestamp/trace는 미확인이다.
