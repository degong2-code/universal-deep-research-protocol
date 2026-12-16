# CURRENT_STATE — 최신 상태

2026-12-16 KST / Phase 0 완료, Phase 1·3 소스 감사, Phase 2 독립 실행 차단, Phase 4 Alpha 실험본 작성.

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

## 미완료

- Repo Scout/DevDex/DRB II는 부분 소스 감사 완료, 추가 실행·권리·평가 데이터/테스트 심층 검사 필요. 신규 Skills 5종 비교와 실제 평가 원본, hyperresearch·Weizhena·BrowseComp 및 개발 정보원 사각지대 탐색 남음.
- P2 공개 pilot 과제/기준/채점 초안 마련. 실행 전 동등 조건 동결, 독립 A/B 실행 및 채점, P1~P5 pilot 준비 완료, holdout·다른 모델 비교 미수행. 현 채팅은 P2 기준 자산을 이미 읽어 독립 baseline으로 사용 불가.
- UDRP.md Alpha 작성, 성능 미검증. G0~G11 출시 게이트 모두 NOT_RUN. BASE-01은 독립 새 모델 세션 호출 도구 미발견으로 BLOCKED(환경), A/B/D 실행 0회.
- 공개 저장소는 실제 확인됨. 라이선스 확정·배포·외부 비용/API 사용 승인 없음.

## 다음 작업

1. #3 EVAL-02/BASE-01: P2 A1/B1/D1 동결 프롬프트를 독립 세션에서 실행하고 원본을 확보해 채점. 사용자 수동 실행 또는 승인된 별도 환경 필요. P1/P3/P4/P5도 실행 가능. 우선 P2의 A/B/D 한 세트 결과 확보에 집중. 별도 실행 환경 미확보 상태에서는 성능 판단이나 Alpha.2 변경 금지.
2. #2 RES-02/03: Prior Scout, Tool Scout, RepoMind, search-first 등 직접 선행 Skill의 구체적 규칙·평가·실패 사례 추가 감사. native code/issue/fork 및 다국어/패키지 탐색 추가(이번 부분 실측 완료). H01~H07 후보 검증.
3. #1 EVAL-01: 기존 scorer 및 비교군 검증, 공개 pilot의 실제 결과로 기준 조정(최종 holdout 전 동결).
4. RES-01/02 병행. 동결된 alpha는 결과를 본 후 덮어쓰지 말고 새 버전으로 개선; 비교 실험을 통해 효과 없는 규칙을 제거. 별도 플랫폼 개발 금지.

상위 헌장의 목표·제품·범위·종료 조건은 유지. 모든 수치 기준과 도구/기술 선택은 연구 및 실험 후 확정한다.
