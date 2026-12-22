# CURRENT_STATE — 최신 상태

2026-12-22 KST / 공개 개발용 7과제 25응답(22최초+3후속) 내용 감사 완료, P7-N 자연 사용 최초 및 Cmp 보충 비교 완료. UDRP-O 분리형 연구 1~4차, O-pilot.1 비교 후보 5개 및 O-only 검증 입력/기준 동결, GitHub 지속 활용 진입점 추가, O01/O02/O04 첫 O-only 배치 3개 최종 인계 평가 완료, 품질 우선 종단 C/D 첫 실제 연구 결과 2개 내용/근거 감사 완료(우열 미입증), 동일 O04 brief+Alpha.4 E 추가 대조 결과 감사 완료(종단 3개 제출, 효과 우열 미입증). 테스트 비용 연구 및 O02 Lite F/G 제한 연구 최초 2개 제출 감사 완료(같은 핵심 추천, 방법론 우위 미입증, 실제 비용 미측정). 독립 trace/환경 및 출시 성능 검증 미완료.

## 실제 확인·작업

- 사용자 생성 저장소 degong2-code/universal-deep-research-protocol, Public, main, admin/push 권한 확인. 초기 README 및 HEAD 717624764b1363b23220a710429b9f11fcc7a2db 확인.
- 로컬 초기화 v0.1 패키지의 8개 문서와 .gitignore를 읽고 GitHub 정본으로 이관·정리. 헌장과 품질 정책 유지. 일부 연구/평가 문서는 내용 기반 정리본이며 바이트 동일 업로드는 아님.
- 초기 근거: [seed evidence](../research/2026-12-16-seed-evidence.md).
- 추가 연구: [개발 자산 발굴/평가 감사](../research/2026-12-16-discovery-evaluation-audit.md). Repo Scout와 DevDex라는 직접적으로 중요한 자산 신규 발견. 실제 커밋·README·LICENSE와 일부 검증/설정 문서 확인. DRB II 데이터 권리 및 평가자·과제 변경 확인. 기존 연구 Skill의 자체 실험 소개 추가 확인.
- 초기화 커밋 24290b51711978e7105e37d0f5b6a497ab9d66d4: main HEAD 및 10개 파일 각각 재조회 성공. 이슈 #1(EVAL-01), #2(RES-02/03), #3(EVAL-02/BASE-01) 등록 확인. INIT-01 완료. 최신 상태 갱신 커밋 SHA는 Git 로그 기준. 프로젝트 자체 라이선스 미정. 외부 코드·데이터 미복제/미실행.

- [실제 구현 감사 및 신규 선행 Skill](../research/2026-12-16-implementation-audit.md): Repo Scout engine/scoring/composer 실제 파일 일부, DevDex scorer/테스트 및 공개 데이터 594행 파싱, DRB II 평가/집계 코드, research-skill 파일 및 신규 개발 선행 탐색 Skill 5종 조회. Prior Scout 자체 비교에서 최종 8과제 양쪽 동률이라는 중요한 반례 확인. H01~H07 가설 등록. 외부 실행 없음.

- [탐색 경로 실측 및 기존 Skill 평가](../research/2026-12-16-search-routes-and-evaluation.md): native repo/code/branch/issue/fork 시도, 중국어 검색 신규 후보, 공식 GitHub 검색 한계 확인, ECC/Prior Scout/Tool Scout/Search First 추가 파일, BrowseComp scorer 부분 감사. H08~H09 후보. 특정 fork API 차단 및 코드 검색 0건/무관 결과 기록. 
- [P2 pilot](../benchmarks/pilot/P2-task.md), [평가자용 기준](../benchmarks/pilot/P2-reference.md), [실행 안내](../benchmarks/pilot/RUN_GUIDE.md) 작성. Paperless-ngx, Docling, PaddleDoc의 실제 고정 SHA 문서/코드/테스트 일부 확인, 원문 조회 실패 후보 별도 표시. 공개 개발용 과제이며 holdout 아님. 독립 실행 0회.

- 첫 단독 실행본 [UDRP 0.1.0-alpha.1](../protocol/UDRP.md) 작성 및 [근거/설계 경계](../protocol/ALPHA_DESIGN.md) 기록. A/B 실행 도구가 없으므로 baseline을 보기 전에 alpha를 동결하여 병행 실험 준비. 성능 미검증. [P2 실행 입력 3개](../benchmarks/pilot/START_HERE.md) 및 [실험 전 채점 보정](../benchmarks/pilot/P2-SCORING-ADDENDUM.md) 작성. R5 D0 필수 참조 제외 및 F/V NA 분모 명시. 실제 실행은 하지 않음.

- [검색 효율 및 실패 진단 연구](../research/2026-12-16-search-efficiency.md): 2026-08 preprint의 검색/활용 실패 분리와 SAFE/통계적 종료 방법의 적용 경계 확인. H10/H11 가설 추가. 개방형 웹의 recall 보장 및 고정 종료 횟수는 채택하지 않음.
- [P3 AI 프로젝트 연속성 pilot](../benchmarks/pilot/P3-task.md) 및 [평가자 기준](../benchmarks/pilot/P3-reference.md), A/B/D 입력 생성. AGENTS.md 원문, Project Continuity·Agent Checkpoint·agent-history-mcp의 pinned 원문/Skill/테스트 일부·LICENSE 확인. P3는 공개 개발 과제. Alpha.1 및 P2 동결 입력 유지. 실제 A/B/D 실행 없음.

- [재사용 가치 연구](../research/2026-12-16-reuse-value.md) 및 [보조 평가 규격](../benchmarks/REUSE_VALUE_RUBRIC.md): 산업 재사용 SLR, 비용 모델 및 AI 개발 생산성 연구 일부 확인. H12 추가, 기능 중복 제거와 순절감의 구간 산술 5개 검산 통과. 실제 개발 절감 미측정. PDF 화면 조회 및 일부 원문 접근 실패 명시.
- [P5 비개발 pilot](../benchmarks/pilot/P5-task.md)과 [평가 기준](../benchmarks/pilot/P5-reference.md), A/B/D 입력 작성. 공식 지침 및 상충 연구의 조건/근거 통합을 평가. 공개 pilot 준비 완료(P2/P3/P5), 독립 실행 0회. Alpha.1 동결 유지.

- [RepoReuse 및 TFT 실제 적용 사례](../research/2026-12-16-reporeuse-and-tft-case.md): RepoReuse 실제 scorer/AST/테스트 소스 일부 감사, 이름 기반 재사용의 한계 확인. 별도 TFT 프로젝트의 기존 890회 historical fixture 실험과 16개 과거 필드 검출 workflow 실제 로그 재조회. 신규 실행 아님. 시간 절감 비교 N/A.
- [P1 TFT 회귀 과제](../benchmarks/pilot/P1-task.md), [평가 기준](../benchmarks/pilot/P1-reference.md) 및 A/B/D 입력 작성. P1/P2/P3/P5 준비, 최종 holdout 아님. Alpha.1 유지. 독립 A/B/D 0회. 실제 비교 병목이 해소되기 전 추가 프로토콜 규칙/평가 설계 확대 우선순위를 낮춘다.

- [금융 분야 실제 적용 smoke](../research/2026-12-16-finance-application-smoke.md): Actual Budget API/import 공식 원문, UpstageAI 국내 세무 계산 및 finance-ai-skills 실제 파일/테스트 일부 조사. 연금소득과 납입 공제 구별, 법령 직접 원문 접근 차단으로 계산 승인 보류. 현재 채팅의 비독립 개발 조사(비교 실험 아님). [P4 과제](../benchmarks/pilot/P4-task.md) 및 기준·입력 3개 추가. P1~P5 모두 준비, 독립 A/B/D 0회. 추가 준비 과제 확대보다 P2 독립 결과가 최우선 병목.

- [실험 직전 무결성 감사](../benchmarks/pilot/PREFLIGHT.md): 15개 입력 재조회, 5개 과제의 A/B/D 동일 목표·공통 조건 및 D의 Alpha.1 전문 일치 확인. P2 F/V 합성 채점 산술/오류 검사 8개 통과. P2 개별 실행 TXT 3개를 로컬 생성하고 Git blob SHA 일치 확인. 독립 실행 도구 재검색 결과 새 세션 실행 기능 없음. A/B/D 0회; 연구 성능 검증이 아닌 preflight. 추가 과제/규칙 확대 중지, 실제 응답 확보만이 다음 핵심 작업.

- [P2 최초 비교 결과](../benchmarks/pilot/P2-FIRST-RUN.md): 사용자 제공 A/B/D 답변 3개 전체 분석 및 핵심 원문 재조회. 답변상 발견 75% 동률, 고정 기준 검증 주장 A/D 25%, B 0%, 판단 9/10 동률. 실제 수행 trace·모델/설정·독립 조건 미제공으로 수행 검증 NA. D의 Docling 이슈/구현 발견은 가치 있으나 #2976 의미 오기, 모두 소규모 통합 구현 누락 및 이름 중심 탐색. [Alpha.2 후보](../protocol/candidates/UDRP-alpha.2.md) 및 [변경 근거](../protocol/candidates/ALPHA2-RATIONALE.md) 작성; Alpha.1 유지, 후보 성능 미검증. 원문 파일 해시만 공개 기록, 제출 원문 미업로드.

- [P2 발견형 질의 사후 진단](../research/2026-12-16-product-free-query-smoke.md): 실제 제품명 없는 웹 질의 3개로 PaddleDoc 재발견 및 신규 후보 local-invoice-ocr 등 발굴, pinned 소스/테스트 일부 조회. 권리·적합성 미확정. 비독립 기전 검증, P2 결과/Alpha.1/2 불변. 제출 원본 SHA-256 재계산으로 P2 B 해시 기록 정정(점수 변경 없음).
- [P3 4군 실행 계획](../benchmarks/pilot/P3-ROUND1-PLAN.md) 사전 동결. 기존 A/B/D1에 별도 D2 입력 추가, 로컬 TXT 4개 Git blob 일치 검증. 기존 기준 분모 11 및 판단 점수 유지, 탐색형 질의/활용 가치/구현 오류/비용 보조 진단을 사전 정의. P3 응답 0회.

- [P3 최초 4군 결과](../benchmarks/pilot/P3-FIRST-RUN.md): 원본 4개 해시/길이 확인 및 핵심 원문 재감사. 보고서 고정 F/V A/B/D2 2/11, D1 5/11; 판단 9/10 전 군. D2만 엄격한 발견형 질의 2/12(첫 4개 중 1), afest/AgathonLi/tagteam-ai의 구체적 메커니즘 발굴 및 staleness 한계의 정확한 해석. A Carry Forward, B Anthropic evaluator, D1 Project Continuity도 유용. D2 출력 공백 분리 수 D1 대비 +21.75%, 고정 recall 감소, SHA 고정 미완료. 실제 독립 성능·비용·우월성 NA. Alpha.1/2 불변, Alpha.3 미작성. 누적 제출 7개.
- [P1 4군 회귀 비교 계획](../benchmarks/pilot/P1-ROUND1-PLAN.md) 및 D2 추가 입력. 기존 P1 기준/입력 유지. 실행 0회.

- 사용자 지시에 따른 [적응형 연구 설계](../research/2026-12-16-adaptive-research.md): 하위 문제별 규칙 복원/불확실 판단/계산 최적화/해결 체계 설계, 정답 존재와 접근 가능성 구분. NASA 표준 소개·Cochrane·NEOS·OR-Tools·최적화 평가 문헌 일부 조회, 합성 5개 조합 산술 검산. H13 추가. [Alpha.3 후보](../protocol/candidates/UDRP-alpha.3.md) 작성(Alpha.2 대비 연구 중심 조정 단락과 이름 검색 예외), [평가 보조안](../benchmarks/ADAPTIVE_RESEARCH_DIAGNOSTIC.md) 작성. 수치 가중치 고정 없음. Alpha.1/2 및 기존 모든 동결 입력/평가 유지. Alpha.3 독립 실행 0회; P1 기존 4군 계획 우선.

- [P6 합성 최적화 과제](../benchmarks/pilot/P6-task.md) 및 [정확 기준](../benchmarks/pilot/P6-reference.md): 40점 4스탯, 12,341개 전수와 4,598개 지배성 축소 비교, 도구 내 동일 저장 스크립트 11/11 검산. 강건 목적 및 탐욕 반례 포함. 실제 게임/연구 성능 검증 아님. [적응형 비교 계획](../benchmarks/pilot/ADAPTIVE-ROUND1-PLAN.md) 동결, P6 A/B/D2/D3 및 P5 D2/D3 추가. P1 기존 4군 계획 유지. P5/P6 D2-D3 쌍 비교로 H13 진단, 독립 실행 아직 0회. Alpha.1~3 변경 없음.

- [P6 독립 구현 교차 검증](../benchmarks/pilot/P6-ORACLE-CROSSCHECK.md): Python Fraction으로 예산 0~40 전수 대비 정확한 값·모든 동률 41/41, 탐욕 2/2. 지배성·오목 이차식 축소 40점 621개, 500점 11,091개 실제 평가(500점 전수 미실행). P5/P6 D2/D3 입력 4/4 일치. 평가자 계산 검증이지 독립 모델 연구 성능 아님. 기존 기준/프로토콜 불변, 신규 답변 없음.

- [P6 D2/D3 최초 비교](../benchmarks/pilot/P6-FIRST-RUN.md): 사용자 제출 2개 해시/전체 내용 감사. 사전 정확성 6/6·판단 8/8 양군, 제출 D3 자체 코드 평가자 로컬 재실행 및 별도 Fraction 검산. 양군 동일한 안전한 축소 알고리즘, D2 500점 최적값까지 보고/D3 후보 수만 보고, D3 검색 4 vs D2 6(자체 보고), 직접 조회 8 동률, 실제 비용/우위 NA. 원문 8종 및 OR-Tools 파일 일부 재확인. Alpha.1~3 동결 유지, 신규 버전 없음. P5 D2/D3 다음 우선. 누적 응답 9개, 3과제.

- [P5 기존 평가 원문 재접근 점검](../benchmarks/pilot/P5-REFERENCE-ACCESS.md): R1/R3/R4 원문 또는 기관 초록 직접 조회, CDC 직접 접근 실패·검색 원문 확보, Twardella 기관 초록 대체 경로 확인. 기존 평가 기준·실험 입력 변경 없음. P5 답변 미확보, 누적 9개 유지.

- [P5 D2/D3 최초 비교](../benchmarks/pilot/P5-FIRST-RUN.md): 원문 2개 해시 및 내용 감사. 고정 전체 그룹 F/V 3/12 양군(R4 부분 발견 F 별도), 동등 기능 R2/R4 충족, 판단 10/10 동률. D2 BB101 원문/여과 단독 CI/운영 지표, D3 2023 메타분석·2026 연구/리뷰·비유의 RCT와 수락 조건. 실제 원문 재검토에서 2026 리뷰 검색 마감 2025-03-19 및 HEPA 부차 결과 누락 확인. 검색/조회 자체보고 12/20 양군. H13 우월성 미입증, Alpha.1~3 유지, 누적 11응답/4과제. [P1 B/D3 직접 비교 보충](../benchmarks/pilot/P1-D3-SUPPLEMENT.md) 및 D3 입력 추가, 기존 계획·기준 보존. P1 결과 없음.

- [P1 B/D3 첫 직접 비교](../benchmarks/pilot/P1-FIRST-RUN.md): 사용자 제출 2개 전문 감사 및 원문 재조회. 고정 F B10/13 D3 7/13(동일 repo 부분 발견 포함 양군10/13), V 0~4/13(접근 결측), 판단 7/10 동률. B set19 branch 발굴, D3 CDTB 구체 필드·academy-library 및 권리 확인 장점. D3 게임 Unreal 전환과 Data Dragon 19.1 변경 혼동, 핵심 엔진 디렉터리 실패 후 대체 파일 조회 미수행, 출력 +26.84%(공백 분리). 평가자 실제 파일 조회 성공, 실행 환경 동일성 미확인. 일반 심층 연구 대비 우월성 미입증. 누적13응답/5과제.
- [Alpha.4 실행 집중 후보](../protocol/candidates/UDRP-alpha.4.md) 및 [변경 근거](../protocol/candidates/ALPHA4-RATIONALE.md): Alpha.3의 세 문단 교체, 중요 결정 중심 다음 조회·대체 원문 접근·결과 압축. Alpha.1~3 및 기존 동결 기준 불변. 성능 미검증. 신규 독립 실행/승격 없음.

- 사용자 지적에 따른 [연속 연구 가설 H14 및 P1 후속 회차 계획](../benchmarks/pilot/P1-CONTINUATION-PLAN.md): 최초 제한 회차 성과와 전체 연속 연구 성과를 구분. P1 D3의 CDTB 심층 확인·명시적 검색/조회 한도 종료는 확인되나 실제 컨텍스트/출력 토큰 제한이나 내부 의도는 미관측. 선행 연구 3개 원문 확인. 원래 B/D3 동일 후속 입력으로 추가 회차 1회씩 비교(추가 12검색/20조회, 누적 최대24/40), 기존 점수 불변. 동등 총예산 2×2 비교는 후속 설계 후보. Alpha.4 그대로, P1-D4 입력만 추가. 신규 답변 0회, 누적 원래 13개 유지.

- [P1 2회차 누적 비교](../benchmarks/pilot/P1-CONTINUATION-RESULT.md): 사용자 제출 2개 해시/내용 감사. B raw 대체 접근으로 Carson 실제 파일 8개/시간·광역·아이템·DPS 구간·빌드 인터페이스, D3 tftkit Set19 실제 설정 및 TFTraits 타이밍 후보/합법성·검증 계약 발견. 양군 중요한 진전, 19.2 원본/권리/실제 게임 검증 미완료. 누적 검색 B18/D3 24, 조회 각40 자체보고. 엄격 F 양군10/13, V B0~4(D2 핵심 구현 부분 V 별도)/D3 3~7, 판단 B8/D3 7. H14 지지 사례이나 내부 의도·토큰 제한·동일 총예산 효과 미입증. 누적 15응답(13 최초+2후속). Alpha.1~4 유지, 다음 P1-D4 1회 및 동일 후속 1회 비교.

- [P1 D4 두 회차 평가](../benchmarks/pilot/P1-D4-RESULT.md): 제출 원문 2개 해시/내용 감사. D4 F10/13, V0~4/13, 판단7→7, B7→8/D3 7→7 유지. D4 tftkit 조기 발견, HexKey/TFT Ninja 필드 단위 대조 및 공식 on-hit 규칙/patch-derived 대안, 출력 공백 수 D3 대비 누적 -22.44%. 핵심 구현 파일 직접 감사 미완료, 실제 현행 상세 원문 재접근 제한(검색 제공 텍스트 지지), 권리/19.2 원천 미확보. 17응답(14최초+3후속)/5과제. P1 최초 3군×2회차 종료. Alpha.1~4 동결, [P4 B/D4 전이 비교](../benchmarks/pilot/P4-D4-PLAN.md) 우선, D4 입력 추가. 기존 평가 기준 불변.

- [P4 B/D4 비교](../benchmarks/pilot/P4-FIRST-RUN.md): 사용자 제출2개 전문/해시 감사. F B6/9 D4 3/9, V 양군0/9, 판단8/10 동률. B OpenFisca·Upstage·추가납입 특례/구체 실제 대조, D4 미공제금 전환 특례(평가자 2026-07-01 시행 공식 원문 재조회, 주장된 12-03 시행본 미확인), Beancount 실제 구조 및 소규모 MCP privacy/grounding. D4 출력 공백 수 +14.08%, 주요 실제 세무/원장 통합 코드 미검증. 누적19응답(16최초+3후속)/6과제. [P2 압축 지시 대조](../benchmarks/pilot/P2-COMPACT-COMPARISON-PLAN.md) 사전 동결: 짧은 내부 대조 Cmp vs 동결 D4, 동일 조건. 새 버전/승격 없음.

- [전략 선택 및 안정성 조사](../research/2026-12-16-strategy-robustness.md): 프롬프트 민감성 및 평가 편향(상반된 연구), PromptEval, Adaptive-RAG 및 복잡성 반대 근거, GEPA 공식 문서/실제 후보 선택 코드·테스트 일부 조회. [3계층 내부 설계 후보](../protocol/STRATEGY_SELECTION_DESIGN.md)와 [안정성 평가 보조안](../benchmarks/ROBUST_EVALUATION.md). 합성 평균/하위 성과, 독립 Bernoulli 0실패 상한 및 최소 실행량 실제 JS 계산. 현재 19응답에 오류율 추정 적용하지 않음. 헌장/G0~G11/동결 입력·Alpha.1~4 불변. P2 Cmp/D4 응답 미확보, 추가 사용자 실험 입력 제작 없음.

- [Dogfooding 01](../research/2026-12-16-dogfooding-01.md): 사용자 제안에 따라 동결 Alpha.4를 자체 개발에 실제 적용. academic-research-skills의 인용 오류/미검증 평가 지시(CC BY-NC) 및 AutoResearchClaw 실제 검증 코드/테스트 일부(MIT) 확인. 조건부 integrity_score가 전체 skipped일 때 1.0 반환하는 사례와 결측 범위 산술 직접 검산. 기존 결측 정책 유지 및 근거·주장·수행 증거 분리. 독립 실험이나 새 후보 승격 아님. P2 Cmp/D4 계획 유지.

- [Dogfooding 02](../research/2026-12-16-dogfooding-02.md): 로컬 제출 원본 메타데이터 19/19 대조, P6 동일 Git blob/SHA256 복원 후 실제 Python 실행 41/41 및 탐욕2/2 통과, B500 축소 결과 재현. 중요 웹 원문 7개 이번 실제 응답에서 재확인, 나머지 과거 웹 조회 주장은 현 회차 재감사 보류. P2 B 해시 정정 경계, P3 실제 실행 전 동결 시각 미확인 명시. P2 native 기능 검색 2개에서 기존 중요 자산 재발견 실패(상위8개 범위), 검색 확대만으로 성과 보장 아님. 기존 보고서 점수·Alpha.1~4·Cmp·G0~G11 불변, 독립 비교 추가 없음.

- [Dogfooding 03](../research/2026-12-16-dogfooding-03.md): native 저장소 검색 5질의×8결과(39 고유 이름), 기능 분해/name·description/README·별점 필드 전환. UniversalInvoiceMail(별2, 기존 후보와 계보 중복 가능), InvoiceFlowAI(외부 LLM 경로 주의), 이메일·문서 필드 추출 비교 연구 실제 구현/테스트·결과 파일·라이선스 부분 감사. git-search-dorker 실제 builder의 primary/strict/broad 확인. 기존 R4 회수 실패 및 선택적 진단 한계 기록. 로컬 19개 원본 메타데이터와 P6 oracle 41/41·탐욕2/2 재확인. 새 Alpha·독립 실험 없음. P2 Cmp/D4 기존 입력 유지.

- [Dogfooding 04](../research/2026-12-16-dogfooding-04.md): SAFE/2026 search failure 진단/HALT 실제 HTML 및 HALT claim coverage 코드·라이선스 부분 조회. Campbell 원문 open은 reCAPTCHA로 실패(검색 발췌만). P2 UniversalInvoiceMail의 실제 수신 중복·수동 import·deu+eng OCR·CSV 안전 게시 코드 감사로 완제품 후보→부분 참고 결정. 정보가치 및 보완 조회 반례 JS 산술 실행. 탐색/집중 감사/종합/종료 전환을 내부 설계에 사례로 추가. 외부 실행/독립 비교/새 Alpha 없음. P2 Cmp/D4 기존 입력 유지.

- [Dogfooding 05](../research/2026-12-16-dogfooding-05.md): Repo Scout composer/compat/test 실제 구현 재감사, Paperless 원본/아카이브 선택과 Docling+Core 실제 입출력·provenance/셀 offsets·권리 확인. P2 결합 설계 및 계약/수락 조건 도출(실제 통합 미실행). 다기능 자산/필수 제약·미확인/연결 비용 JS 합성 예시 전수 검산. P1 Riot FAQ 이번 실제 반환 본문에서 Set18 전환 발표 일정 확인, 기존 웹 감사의 당시 실행 증거 범위 명시, 오류 flag 조건부. 동일 P6 로컬 blob/해시와 Python 41/41·탐욕2/2 재실행 확인. Alpha.1~4/Cmp/출시 기준 유지. 신규 독립 응답 없음, P2 Cmp/D4 기존 비교가 다음 병목.

- [Dogfooding 06](../research/2026-12-16-dogfooding-06.md): P2-Cmp/D4 목표·공통 조건·Alpha.4 전문 일치 검산, 기존 P2 파일 3/3 메타데이터 대조, Paperless/PaddleDoc 관련 pinned 원문 재조회. Python 표준 라이브러리 합성 반례 3개 그룹 통과(수신 사건/raw/첨부 식별, MIME 중첩, 파생본 식별). 이전 웹 확인 주장의 당시 원시 도구 기록은 인증하지 않음. 동결 기준/입력 불변, 독립 비교 대기. 자체 연구 확장보다 독립 비교 확보 우선.

- P2 비교 실행 입력 두 TXT 로컬 복원 및 Git blob 원본 일치 확인. Raw URL 직접 접근 실패 대체. 합성 fixture 동일 코드 재실행 3그룹 PASS. P1 엔진 전환(18)과 Data Dragon export 변경(19.1) 구분은 이번 공식 검색 반환 근거로 보완, 직접 조회 시 구버전 반환 및 일부 접근 실패 기록. 신규 독립 응답 없음. 반복적인 자체 연구 확장보다 P2 두 응답 확보 우선.

- [P2 Cmp/D4 비교 결과](../benchmarks/pilot/P2-COMPACT-COMPARISON-RESULT.md): 신규 제출2개 원본 해시/전문 감사. 기존 F 양군9/12, V Cmp0/D4 3, 판단9/10 동률. D4 원문 복구/후처리 계약/언어·전자서명 및 img2table·PDF_Image_DataExtractor 발굴 우수 사례; Cmp RFC9051 UIDVALIDITY/멱등·수락 조건 및 parser 코드 일부 우수. 평가자 실제 native 원문과 웹 반환으로 일부 재검증, D4 신규 자산 실제 코드·MIT 추가 감사(실험군 가산 금지). D4 출력 공백 수 +15.20%, 비용 미측정. 21응답(18최초+3후속)/6과제. Cmp/D4 동결 보존, 새 Alpha/승격 없음. P2 반복 대신 새 실제 과제의 전이·검증된 재사용 가치 및 안정성 비교. 과거 원시 웹 반환이 없는 평가자 독립 확인 판정 보류/철회, 기존 보고서 기반 점수 보존.

- [실제 사용성 평가 방향](../benchmarks/NATURAL_USE_EVALUATION.md): 사용자 확인에 따라 자연스러운 목표 서술(길이 자유) + 고정 UDRP.md 첨부를 기본 사용 형태로 명확화. 기존 상세 입력/통제 예산 비교와 제품 사용성 검증 분리. Cmp도 고정 재사용 파일이면 정당한 비교 후보, 매 과제 맞춤 프롬프트 제작을 사용자에게 요구하지 않음. 다음 신규 과제에서 실제 첨부·자연 목표 우선, 사용자 개입/연구 범위 발견/권한/비용 평가. 기존 21응답·동결 후보·출시 기준 유지. 신규 실행 및 입력 미제작.

- [P7-N 자연 사용 비교 사전 계획](../benchmarks/pilot/P7-N-PLAN.md) 및 제한된 참조 집합 동결: 새 웹사이트 공지/모집 글 및 내용 변경 모니터링 과제. A 자연 요청, B 동일 요청+일반 심층 조사 한 문장, D4 동일 A+원본 UDRP.md 파일 첨부. 실제 자원 규모 관측, 별도 인위적 검색/출력 상한 없음. 평가자 실제 공개 웹 검색과 3개 native 저장소의 관련 코드/테스트/권리 근거 일부 확인. 사용성·재사용 가치 및 F/V를 분리 평가. 신규 응답 0, 기존 21개 및 Alpha.1~4/Cmp/출시 기준 유지. 공개 개발용이며 최종 holdout 아님.

- [P7-N 자연 사용 비교 결과](../benchmarks/pilot/P7-N-FIRST-RUN.md): 사용자 제출 A/B/D4 3개 전문 및 해시 감사. 동결 보고서 F 양군 포함 3군 모두9/9, V A0/B0/D4 6/9( B R1 경계 사례 별도), 판단 A8/B8/D4 9/10. A 자발적 핵심 문제 정의, B 국내 공개 수집기·상용 서비스 탐색 폭, D4 FreshRSS 1.31.0 GUID/해시/unread 실제 코드, changedetection.io 0.71.3 이력 API·SSRF 패치 경계, Huginn 제한 비교, Ever Jobs 실패 계약 확인. 평가자 별도 원문 재조회, 실행자 점수 소급 가산 없음. D4 출력 공백 분리 B 대비 -28.52%, A 대비 +35.29%, 실제 비용/trace/환경 NA. 24응답(21최초+3후속)/7과제, 보편적 우위 미입증. Alpha.1~4/Cmp 및 G0~G11 동결, 신규 후보 없음. P7 재제출 불필요. 고정 경량 파일 비교/반복·다모델 등 후속 계획은 별도 사전 동결.

- [Dogfooding 07](../research/2026-12-16-dogfooding-07.md): P7-N 원본3/3 메타데이터 재검산, 핵심 웹 원문 3건 이번 실제 직접 재조회, FeedLantern tree→핵심 detection/extraction/test 파일 및 MIT, KAUWebCrawler 실제 parser/client와 권리 미확인 경계 확인. 평가자 추가 감사로 기존 점수 불변. [P7-N-Cmp 보충 계획](../benchmarks/pilot/P7-N-Cmp-PLAN.md) 및 [고정 경량 첨부 파일](../protocol/candidates/UDRP-Cmp.md) 동결. 기존 P2 Cmp 416자 원문만 추출, 새 Alpha 없음. 기존 A/B/D4 재실행 없이 Cmp 1응답만 추가 요청. 24응답/7과제 유지, 독립 검증 및 출시 미완료.

- [P7-N-Cmp 보충 결과](../benchmarks/pilot/P7-N-Cmp-RESULT.md): 사용자 제출 1개 원문 해시·판단 감사, 기존 A/B/D4 점수 동결. Cmp F9/9, V3/9(경계6), 판단9/10, 2121 공백 분리 출력(D4 대비 -46.49%, 비용 NA), 자체 보고 검색28. changedetection.io 회귀 테스트 및 RSS Workshop 최초 상세 본문 보존 한계·MIT, FeedLantern 정상화 키/health 테스트, Distill 공식 문서/가격표 불일치 근거 부분 재조회. D4의 릴리스/보안/구현 깊이와 상호 보완, Cmp 강한 경량 후보. 기존 P7 종료, 새 자연 과제의 Cmp/D4 직접 반복 및 다모델/holdout 우선. 25응답/7과제, 동결 후보 및 G0~G11 유지, 우월성/안정성/실제 비용 우위 미입증.

- [UDRP-O 분리형 아키텍처 연구 01](../research/2026-12-18-udrp-o-architecture-01.md): 사용자 승인 신규 핵심 가설 HO1~HO5. 자연 목표+O, 선택적 인터뷰 및 연구 요청서/모듈 선택→실제 연구. 동결 Alpha.4 자체 적용. LangChain Open Deep Research 실제 clarify/brief/structured state, GitHub Spec Kit 질문 중요도·명세 반영, RePrompter의 출력 형태 라우팅/프롬프트 생성 실제 Skill, Adaptive-RAG 분류 실패, AskBench/RegretBench의 종단 인터뷰 평가·RegretBench 실제 evaluator 비용 분리 일부 감사. 웹 검색12, native repo 검색5, 외부 파일20, commit6, web 직접조회 7(5성공/2실패). 기존 25응답/7과제 및 점수, 헌장 §3 단일 제품 및 G0~G11 동결. 신규 O 실행 파일/전문 모듈/독립 실험 없음. 사용자 관측 P7-N Instant 시작 시 A 유지/B·Cmp·D4 High 자동 전환 안내는 연구 변수로 별도 기록(실제 내부 모델/원시 trace 미확인, 신규 A 평가 보류). 신규 아키텍처 우월성 미입증. 다음은 직접 선행 자산 및 질문/분류·인계 실패 반례 심층 감사 후 최소 후보 동결, 종단/분리 효과 검증.

- [UDRP-O 분리형 아키텍처 연구 02](../research/2026-12-18-udrp-o-architecture-02.md): SuperCorks requirements-interview 실제 Skill/context-sweep(라이선스 경로 404), kj648 Requirement Clarifier 실제 질문 규칙/회신·인용 검사 코드·CI/MIT(동일 HEAD fork 중복), IN3 실제 회수율의 조건부 분모 및 GPT 파싱, QuestBench 실제 평가 진입점과 단계 분리, AskToAct·ClarifyGPT·AskBench 부분 감사. 중요 사용자 결정 vs 외부 조사 vs 이연/위임/조건부, 인계의 출처·필수 제약·실제 모듈·권한 계약 초안. 합성 JS 분기 10/10·구조 검사 7/7 및 선택 편향 1/1 vs 1/2 검산(모델 성능 아님). 웹 검색12, native repo 검색6(중복1), 외부 파일20(18성공/2실패), 외부 HEAD6; 외부 코드 실행 없음. 기존 25응답/7과제, Alpha.1~4/Cmp 및 G0~G11 불변. 다음은 전문 연구 행동 경계·복합/미분류·모듈 선택 선행 구현 감사 및 최소 비교 후보 준비. O 실행 파일/파일 수/특화 파일 이름/우월성 미확정.

- [UDRP-O 분리형 아키텍처 연구 03](../research/2026-12-18-udrp-o-architecture-03.md): Semantic Router 실제 단일/복수/거절 및 top1 calibration 경계, SkillRouter 실제 rank/복수 필수 Skill 평가 및 generic-only/정답 pool 결측 제외, Research Harness workflow·깊이·format 분리와 수동 replay 경계, 직접 Markdown research Skill 및 라우팅 설계 부분 감사. 공개 개발 7과제 수동 주석 11행동, 단일 선택 7/11·완전 coverage 4/7(실제 성능 아님), 구조 합성 검사6/6. [O-pilot.1](../protocol/o-pilot.1/) O 요청 분류·인터뷰/인계, A 재사용, B 권위 규칙 복원, C 불확실 근거, D 계산/최적화 총5개 독립 MD 비교 후보 동결 및 재조회5/5. 기존 Alpha.4 fallback. 문자 수 O+단일 모듈4989~5164 vs Alpha.4 5784, O+A+B+D 9379(실제 token/cost 아님). 웹 검색12, native 저장소 검색4, 외부 파일20(18성공/2실패), 외부 HEAD9. 독립 신규 응답0, 기존25/7 및 Alpha.1~4/Cmp/헌장/G0~G11 불변. 다음은 O-only 사전 동결 케이스 및 실제 독립 실행, 동일 brief+범용/전문 비교, end-to-end 비용/품질, 복합·fallback 검증. 정식 출시/우월성/최종 분할 개수 미확정.

- [UDRP-O 분리형 아키텍처 연구 04](../research/2026-12-18-udrp-o-architecture-04.md): 사용자 제안에 따라 [GitHub 지속 활용 시작 안내](../protocol/o-pilot.1/START_HERE.md) 및 루트 README 링크 추가. 저장소 public metadata 재확인, 고정 ref ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89에서 O/A/B/C/D/Alpha.4/Cmp 정확한 blob 조회 7/7 성공. 일반 web raw/blob O 직접 open 2/2 실패(다른 AI/새 채팅 접근 보장 못 함). 원문 GitHub 연결 우선, 접근 불가 시 동일 파일 직접 첨부, 같은 채팅/새 채팅 실행 방식을 구별. [O-only 입력 8개](../benchmarks/o-pilot.1/INPUTS.md) 및 [평가자 기준](../benchmarks/o-pilot.1/O-ONLY-PLAN.md) 사전 동결, 먼저 O01/02/04 3세션. 구조 preflight 8/8(실제 모델 성능 아님). 독립 실행 0회, 이전 25응답/7과제 및 모든 정본 후보/헌장/출시 기준 불변. 다음은 사용자 독립 3세션의 모든 질문·답변·최종 인계·링크 접근/모델 자동 전환 기록 확보 후 실제 평가.

- [O-only O01 최초 결과](../benchmarks/o-pilot.1/O01-FIRST-RESULT.md): 사용자 제출 1개 응답 내용 감사. 기존 O01 입력 115자와 최종 연구 요청문 완전 일치, 보존 필수 의미 그룹4/4, 질문0(기대 일치, 필수 질문 회수 분모0/NA), A 단독 및 부수 B 판단 적절, 원문/선택 A 미조회 상태 정직하게 보고. 실행자가 O 원문 29행 확인 주장, 평가자 현재 main·고정 ref 동일 blob 실제 33행(비공백28); 계수/실행 trace 미확인으로 ACCESS 자기보고1, 객관적 실행 확인 NA. A 고정 원문 평가자 직접 조회 성공. 선택 A 고정 링크 제공 누락은 사전 기준 실패 아닌 사용자 마찰 개선 후보. 모델·자동 라우팅·시간/비용·독립 조건 미확인. O-only 1개 별도, 이전 25응답/7과제·동결 후보·G0~G11 불변. 다음 O02와 O04 독립 결과 확보.

- [O-only O02 중간 관측](../benchmarks/o-pilot.1/O02-INTERIM-RESULT.md): 사용자 확인 O01 및 O02 최초 응답 모두 6.2 Sol Instant 유지(자동 High 전환 표시 없음; 실제 내부 trace/비용 미확인). O02 필수 외부 전송 권한 Q1 질문 적절, 양식/환경 Q2·Q3 각각 관련 있으나 미결 상태를 조건부로 위임할 수 있는 선택적 질문, 미정 선택지 제공. 초기 질문3(필수1/선택적2), 요구 의미 그룹7/7 분석 단계 인지, A 단독/Alpha.4 fallback 잠정 적절. 사용자 답변 및 최종 인계 아직 미제출, 중요 정보 회수·최종 보존·H 판정 pending. 동일 고정 O 29행 조회 자기보고/실행 trace 미확인. O-only 제출2(완료1+진행1) 별도, 기존25/7 및 동결 후보 불변. 다음 고정 Q1 답변·Q2/Q3 미정 위임 전달 후 O02 최종 결과 확보, O04 Instant, 이후 새 High 대조 조건 별도 기록.
- [O-only O02 최종 인계 감사](../benchmarks/o-pilot.1/O02-FINAL-RESULT.md): 사용자 제공 최종 응답을 사전 입력/고정 답변에 대조. 필수 권한 정보 회수 1/1(실행 사례 분모; O08 미실행), 7/7 요구 의미 및 외부 전송 금지·이메일 수신 예외 보존, 양식/환경 미정의 연구 위임 수용, 질문3(필수1/관련 선택적2)·왕복1·사용자 답변1·추가 질문0. A 단독 및 독립 brief 적합, 고정 A 링크 미제공은 사용자 마찰 후보, 실물 확보 미확인. 최초 O01/02 Instant 유지 사용자 관측, O02 최종 모델 및 실제 trace/비용 NA. O-only 완료2/8, 첫 배치2/3. 이전25/7, 동결 후보·기준·G0~G11 불변. 다음 O04 동일 고정 O 링크/Instant 새 세션, 이후 같은 입력/답변의 High 대조 검토.
- [O-only O04 중간 인터뷰 및 연구 우선순위](../benchmarks/o-pilot.1/O04-INTERIM-RESULT.md): 사용자 확정 — 처음부터 정확한 입력을 구성하여 높은 연구 결과 품질을 얻는 것이 모델 사용량 절약보다 우선, Instant 품질 동등성은 부가 가치. O04 최초 응답 B+A+D 및 B/A 병행→규칙·구현 정합성→D 조건부 검산 적절, 수학 정확성과 실제 게임 재현성 구분. 원문에 유사 게임 복합 예시가 있으므로 label 일치 일반화 한계. Q1~3 모두 관련 선택적 질문(전투 범위·아이템 후보·미확인 규칙 처리), 조건별 연구 위임 허용. 실제 원문 접근 로그·O04 모델 표시 NA. 최종 brief 대기, 사전 답변 스크립트로 3개 미정 위임 후 평가. 완료2/8, 첫 배치2/3, O04 진행 중. 입력·평가 및 후보 동결 유지. 다음 종단 연구 품질 비교를 주목표, High/Instant 비용·동등성은 보조 변수.
- [O-only O04 최종 및 첫 배치 감사](../benchmarks/o-pilot.1/O04-FINAL-RESULT.md): 고정 답변 후 추가 질문 없이 미정 3개 연구 위임 및 B+A+D·순서·조건부 결론 보존. 실제 게임 규칙 전제이나 합법 조합 제약 직접 명시 부족은 후속 검증 항목. 첫 배치 O01/O02/O04 3/3 완료(동결 전체8 중3), 질문 합계6(필수1/관련 선택적5), 왕복2, 중요 정보 회수1/1(O08 미실행), 실제 접근 trace 및 O04 모델 미확인, 고정 선택 링크 미제공3/3. 내용 평가와 실제 성능 검증 구분. 기존25/7 및 후보·기준 불변.
- [O04 종단 품질 비교 사전 계획](../benchmarks/o-pilot.1/O04-E2E-PLAN.md), [독립 실행 입력](../benchmarks/o-pilot.1/O04-E2E-INPUTS.md) 동결. 사용자 품질 우선에 따라 첫 C(원 요청+동일 위임 정보+Alpha.4) vs D(O04 실제 독립 brief+B/A/D) 동일 Sol High 새 세션 본 연구 비교. 고정 파일4개 재조회 완료, 최초 실제 응답0, 제약·접근 실패 처리 동일. 규칙 복원/자산 발견·실사/범위 결정/정확 계산 계약·검산/재사용/증거/유용성 사전 평가. 구조화 효과+전문 파일 효과 혼재, A/B 및 same-brief 대조 후속, 비용 보조. 일반화/우월성 미입증.
- [O04 E2E 최초 C/D 비교](../benchmarks/o-pilot.1/O04-E2E-FIRST-RESULT.md), 2026-12-21: 사용자 제출 두 보고서 전문 및 해시 확인, 공식 패치/개발자 문서·두 엔진 고정 소스·JSON(88/45/91/31)·웹 도구 방법론·부분 구현 표본 감사, 양군 산술 검산 일치. 핵심은 동일 Hayato 19.1c 전투·검산 엔진 및 Carson 19.2 추출/챔피언 코드 발견, 패치 불일치·권리 조건부. C는 Ashe 0.45 vs 0.40 등 5개 대조, 폭넓은 부분 구현/pin·선택 편향; D는 Jax/Kai'Sa 타이밍, 레코드 수 차이, log DPS 구간, TFTraits 12 후보 제한, 미지원/검산 계약 및 순위 역전. 핵심 결과 품질 혼재, D/C 우월성 미입증. 최초 실제 제출2(기존25 별도), 실행 trace/모델·비용 NA, D 검색/조회 자체보고/C 미기재. 코드 실행 없음; Hayato 기존 보정 표본/독립 수락 미완료와 damage.rs 묶음 표시 vs audit.rs 실제 재계산, D Indomitable 툴팁 해석/출처 pin 개선. 다음 동일 O04 최종 brief+Alpha.4 추가 대조 또는 O02 독립 전이 검증, 동결 파일·기준·기존 기록 유지.
- [O04 E 추가 대조 계획](../benchmarks/o-pilot.1/O04-E2E-E-PLAN.md), [동결 실행 입력](../benchmarks/o-pilot.1/O04-E2E-E-INPUT.md): D 최종 brief를 보존하고 적용 방법론 문장/링크만 C의 동일 Alpha.4로 교체, 문자열 자동 대조 성공 및 공통 운영 지시 동일 확인. C↔E 구조화/구체화 차이, D↔E 전문 묶음/범용 조건 비교; 단일 표본·사후 추가·모델/원천 시점 등 교란 유의. 이전 C/D 계획·결과·프로토콜 및 평가 축 불변. E 독립 실행 0, 사용자 첫 연구 응답 대기.
- [O04 E 추가 대조 결과 및 C/D/E 감사](../benchmarks/o-pilot.1/O04-E2E-E-RESULT.md), 2026-12-21: E 제출 전문 및 SHA256 확인, 공식 규칙·고정 코드·테스트 일부 직접 재확인. E는 TFT Fight Lab PBE 값과 실제 패치 불일치, QuanBip 데이터 출처 manifest, 중국 금삽삽 조합 제약 코드, Hayato 보정·독립 acceptance 미완료, Riot 개발 정책을 추가 실사. C/D 공통 Carson 19.2 자산은 E 미발견으로 현행 규칙·타이밍 확보의 핵심 누락; C/D가 이번 과제의 해당 축에서 앞서나 E 신규 자산의 가치 별도. C↔E O 구조화 효과 및 D↔E 전문 묶음 효과 단일 표본으로 미입증, 실제 모델/trace/시간/비용 NA, 코드 실행 없음. 종단 제출3(기존25/7 및 O-only 별도), 동결 후보·평가 기준 불변. 신규 가설은 탐색 누락 안정성 및 중요 자료 회수의 독립 재검증. 다음 O02 동일 확정 정보 기반 종단 전이 우선, 반복 TFT 및 프로토콜 개정은 보류.

- [평가 비용 절감 설계](../research/2026-12-22-evaluation-efficiency.md): 사용자 요청에 따라 BrowseComp, DevDex, DRB II, Anthropic agent evals, tinyBenchmarks, AI Agents That Matter, OpenAI eval guide, LLM judge 편향 연구 검토. L0 기존 감사 재사용 → L1 국소 기능/회귀 → L2 동일 제한 실제 연구/증거 카드 → L3 선별 후보 완전 종단 및 정식 출시 검증 → L4 실사용 누적 관측 후보. 생산용 연구 깊이 제한이나 출시 게이트 완화 아님. O04 기존 감사 축약 시연(현행 자산 결측 식별 가능, 독립 검출 감도 미측정), 실제 시간/token 절감 미입증. [O02 Lite 사전 계획](../benchmarks/o-pilot.1/O02-LITE-PLAN.md), [F/G 독립 복사 입력](../benchmarks/o-pilot.1/O02-LITE-INPUTS.md) 동결. 동일 확인 조건, 자연+Alpha.4 vs O 최종+A, 검색8/직접조회12 한도 및 결과700~1000어절 목표, 결정적 증거 감사. 새 연구 실제 제출0, 25/7·O-only3·O04 E2E3 및 후보·기준 불변. 다음 새 독립 두 결과만 확보 후 차별 주장/중대 실패 확인; 혼재 시 동일 반복 보류, 실제 다른 과제 및 필요시 선별 종단. 비용·품질 교환 가설, 품질 우선 유지.

- [O02 Lite F/G 최초 결과 감사](../benchmarks/o-pilot.1/O02-LITE-RESULT.md), 2026-12-22: 사용자 제출 두 응답, 검색8/직접조회12 각각 자기보고(성공 F11/G10), 동일 핵심 Paperless-ngx+Docling+Tesseract 및 로컬 처리 추천. F 실제 blocking postconsume 경로·RapidOCR 언어 제한, G 수신기 격리·Docling 원격/외부플러그인/로컬 모델 옵션·Invoice Maid 통합 후보 D1 추가 가치. 핵심 고정 P2 회귀 F 각각9/13(보조 진단), PaddleDoc 직접 통합 코드/테스트 공통 누락. TableOCR 루트 README404로 신규 품질/권리 미검증. 평가자 외부 고유 원문6(5확보/1실패, 동일 OCR 문서 open3/find2), 기존 P2 근거 재사용. 같은 핵심 결론/차이 혼재, 분리 효과와 비용 절감·전체 종단 대체 미입증. 실제 실행 모델·독립성·trace·비용 NA, 블라인드 아님, 외부 코드 실행 없음. Lite 제출2(이전25/7·O-only3·O04 E2E3 별도). 동결 후보·평가 기준·출시 게이트 유지. 동일 F/G 반복 보류, 실제 새 과제 L4 및 필요시 O07/O08 국소 검증, 공통 중요 자산 누락/부분 재사용 검증 안정성 개선 가설 우선. 정식 종단 및 holdout 필수.

## 미완료

- Repo Scout/DevDex/DRB II는 부분 소스 감사 완료, 추가 실행·권리·평가 데이터/테스트 심층 검사 필요. 신규 Skills 5종 비교와 실제 평가 원본, hyperresearch·Weizhena·BrowseComp 및 개발 정보원 사각지대 탐색 남음.
- P2 5개, P3 4개, P6 2개, P5 2개, P1 6개(3군×2회차), P4 2개, P7-N 4개(기존3+Cmp1) 사용자 제공 응답 내용 감사 완료. 반복 실행/실제 도구 로그 및 모델·독립 조건 확인, 블라인드 채점, holdout·다른 모델 비교 미수행. 현재 채팅은 독립 baseline 실행자로 사용 불가.
- UDRP.md Alpha.1 동결 유지, 별도 Alpha.2 후보 P3 비교 1회(성능 우위 미입증), Alpha.3 적응형 연구 후보 P6/P5/P1 각 1회(우월성 미입증), Alpha.4 실행 집중 후보 P1 2회차, P4 첫 비교 및 P2 Cmp 비교 완료(우월성 미입증). G0~G11 출시 게이트 모두 NOT_RUN. BASE-01 사용자 제공 25응답 확보(22 최초+3 후속)(실행 환경 및 trace 미확인), 직접 독립 실행 도구는 없음.
- 공개 저장소는 실제 확인됨. 라이선스 확정·배포·외부 비용/API 사용 승인 없음.

## 다음 작업

0. **UDRP-O 분리형 아키텍처 HO 연구 우선**: 기존 단일 Alpha.4/Cmp와 별도 연구 후보로 유지. 1~3차 선행 연구 및 O-pilot.1 O/A/B/C/D 다섯 실행용 비교 후보 동결 완료. O 단독 사전 동결 입력 8개 및 평가 기준 작성 완료. GitHub 정본 7개 pin 조회 성공, 일반 웹 원문 조회 실패는 별도 접근 변수. O01 사용자 제공 결과 내용 감사 완료(실행 환경·trace 미확인), O02 최종 인계 감사 완료(최초 응답 Instant 유지 사용자 관측, 후속 모델 미확인), O04 최종 인계 감사 및 첫 배치 완료, O04 E2E C/D 첫 제출 2개 감사 완료(혼재, 실제 모델/trace 미확인), same-brief Alpha.4 E 추가 대조 1개 감사 완료, C/E 및 D/E 효과 미입증; O02 Lite F/G 최초 2개 감사 완료(동일 핵심 추천·강점 혼재, 비용 절감 미측정); 다음은 동일 과제 재실행보다 실제 새로운 과제 L4/필요시 O07·O08 국소 검증, 중요한 구현·부분 재사용 누락 방지 안정성 연구 우선, 선별 종단/일반 지시 A/B 후속 검토. L0~L4 평가 비용 전략은 연구 후보로 적용, 출시 반복/holdout/다모델 요건 및 생산 품질 불변. 사용자 확정 품질 우선(높은 결과 품질을 위한 초회 입력), 동일 입력 High/Instant 비교 및 사용량 절약은 보조 변수. 분류·파일 수·효과는 가설이며 기존 범용 필요성도 검증한다. 별도 플랫폼 구현 금지, 단일 제품 헌장 변경은 검증 결과와 사용자 승인 후. 25응답 역사적 기록 유지 및 모델 자동 전환 변수 별도 관측.

1. #3 EVAL-02/BASE-01: P2 최초 응답의 모델/환경/독립성 기록 보완(확인 가능한 범위). P6/P5 D2-D3 및 P1 B/D3/D4 두 회차 평가 완료. P4 B/D4 최초 전이 비교 완료. P2 Cmp/D4 압축 지시 대조 완료. P7-N 자연 목표 + 고정 파일 첨부 방식 A/B/D4 3개 첫 응답 평가 완료. 고정 Cmp 파일 보충 응답 확보 및 평가 완료(기존 3군 재실행 없음). P7 종료. 다음 새 자연 과제에서 Cmp/D4 직접 비교를 별도 사전 동결하고 반복·다모델 검증, 사용자 개입/실제 자원 관측 및 동일 총예산 통제·외부 공개 대조군·새로운 holdout 검증 우선. Alpha.1~4 동결 유지. 결과를 보고 개선 후보의 효과/부작용 분석. 첫 결과로 우월성 확정 금지.
2. #2 RES-02/03: Prior Scout, Tool Scout, RepoMind, search-first 등 직접 선행 Skill의 구체적 규칙·평가·실패 사례 추가 감사. native code/issue/fork 및 다국어/패키지 탐색 추가(이번 부분 실측 완료). H01~H07 후보 검증.
3. #1 EVAL-01: 기존 scorer 및 비교군 검증, 공개 pilot의 실제 결과로 기준 조정(최종 holdout 전 동결).
4. RES-01/02 병행. 동결된 alpha는 결과를 본 후 덮어쓰지 말고 새 버전으로 개선; 비교 실험을 통해 효과 없는 규칙을 제거. 별도 플랫폼 개발 금지.

상위 헌장의 목표·제품·범위·종료 조건은 유지. 모든 수치 기준과 도구/기술 선택은 연구 및 실험 후 확정한다.
