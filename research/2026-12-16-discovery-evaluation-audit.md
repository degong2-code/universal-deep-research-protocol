# 2026-12-16 — 개발 자산 발굴 및 평가 자산 추가 조사

범위: EVAL-01, RES-02/03 부분 진전. 새로 발견한 프로젝트가 UDRP의 특화 목표에 직접 대응한다. 실행하지 않았으므로 D1 또는 D2 부분으로만 표시.

## 1. Repo Scout — 직접 경쟁/재사용 후보

https://github.com/Virus-101/Repo-Scout/tree/6562b28e07e8f9141addb19e0913006a31490868 (2026-11-11 UTC).
README, LICENSE(MIT blob 1787598d241c22a091483f1ebc3c29559d0b3fad), docs/development/validation-status.md 앞부분(blob 691a763dbb01e76e6c673467c84a91bfde6f48d3) 실제 조회. D1, 구현 감사 전.

- 자연어 목표→구성요소/검색어 분해→다수 생태계 검색→요구 적응형 점수→유력 후보 정적 감사→호환 가능한 조합과 실행 전략. 사용자 명시 요구와 가정 구분.
- README상 GitHub/GitLab/Codeberg/npm/PyPI/crates/Maven/arXiv/Papers with Code/awesome lists/웹 문서. 출처 종류 구분, 정적 파일·manifest·OSV·라이선스·호환성. 스타에 낮은 비중을 두고 누락/추정 요인 명시. CLI/MCP/Skill 제공. 사용자 승인 없는 clone/install/execute 금지 방향.
- 프로젝트 자체 검증 문서에는 180개 이상 테스트, 실제 MCP stdio 연결, clean install, 일부 공급처 live test 및 benchmark 기록이 명시됨. Maven timeout, Codeberg HTTP 429, Papers with Code unavailable도 보고. 이는 개발자 자체 결과, UDRP 독립 실행 결과 아님.
- v0.1.0 당시 npm 미출시. 문서만 읽었으며 실제 scoring/solution composer/검색 adapter/테스트/실행·라이선스 의존성 미감사. 대규모 의존성 설치를 먼저 하지 않는다.
- 잠정 판단: 기존 research agent보다 UDRP의 개발 특화 목표에 더 직접적인 구현 선례. 기능을 통째로 재개발하지 말고 코드·Skill·검증 방법·조합 및 호환성 판단을 먼저 감사한다. 핵심 단독 Markdown과 선택적 도구 분리 유지. 구현 재사용은 아직 결정하지 않았다.

## 2. DevDex Eval — 개발자 검색 벤치마크

https://github.com/firecrawl/benchmark-devdex/tree/2118595750c971b6460f0674ecf6ca9390f1fc8c (2026-11-02 UTC).
README, LICENSE(MIT blob cc624a57cedb88b1bf8370a5ab6ed97196e2e3b7), pyproject.toml(blob 23987863de91c4e97ce59d569ce78f320dd498aa) 실제 조회.

| 트랙 | 전체 과제 수(README) | 기준 답 |
|---|---:|---|
| repo | 393 | 저장소 |
| issue/PR | 400 | 해결 이슈 또는 PR |
| docs | 386 | 기술 문서 |

공개 샘플 594개, 나머지 보류. 상위 10개 인용에서 recall/MRR, deterministic scorer, 동일 agent 및 도구 조건을 비교하는 설계. README의 단일 Claude 환경 자체 보고 결과: repo recall에서 일반 웹 0.807, GitHub CLI 0.234, Parallel 0.819; issue/PR에서는 각각 0.275, 0.469, 0.629. 전체 결론을 일반화할 수 없으며 native web/CLI의 우열은 트랙별 다름. vendor 개발 벤치마크, 특정 모델·도구·질문 및 시점의 평가로 해석한다. 실제 과제/채점 코드/정답 정규화/결과 통계 미감사. 비용 및 API 의존성 있음. 실제로 실행하지 않았다.

활용 후보: 저장소 발견·문서·버그 해결 검색을 별도 평가, 도구별 역할 분리, 검색 결과의 객관적 URL 정규화/recall/MRR, holdout과 no-tool control. 단일 기준 URL을 찾는 것은 사용자 문제 해결의 모든 유용한 자산을 찾는 것과 다르므로 UDRP에는 추가 multi-asset/novel asset/재사용 평가 필요. README를 근거로 특정 도구 구매나 필수 도입을 결정하지 않는다.

## 3. DeepResearch Bench II — 최신 평가 규격 변동

https://github.com/imlrz/DeepResearch-Bench-II/tree/ca2d511449646318535fd88c00790f4e85f18a7f (2026-11-23 UTC).
README, LICENSE Apache-2.0(blob 49e47117cf75d921068c77618afc3876ac71c4cb), DATA_LICENSE(blob 75034dc10144ad62abff5e78b962260755c78cef) 실제 조회(D1).

- expert report를 세부 rubric으로 분해하여 정보 발견/분석/표현 평가. 132개 과제 원래 규모, 9,430 rubrics. README상 2026-08 평가자 변경, 10월 이후 112/114번 과제 일시 제외로 현행 leaderboard 130개 기준. 과거 점수와 현재 평가자를 섞지 않는다.
- 코드 Apache-2.0과 데이터 권리 별도. 129개 CC BY 4.0, idx26/110 CC BY-NC 4.0, idx119 CC0로 DATA_LICENSE 명시. 실제 재배포 전 태스크별 조건 확인. 자료 원문 미복제.
- 평가자, 데이터, 과제 포함/제외를 실험별 고정해야 한다. 사용자에게 검증된 비교 우위라는 말을 하기 전에 judge 편향/실행 환경/누락과 claim-grounding을 확인한다.
- 후속: 실제 rubric 스키마와 평가 코드, 평가 출력 검증. 현재 채점/실행 미수행.

## 4. 연구 Skill 및 Harness 추가 원문

- https://github.com/hec-ovi/research-skill/tree/109589751168ab42f929f3cd1741bd2946b4880b : README 및 LICENSE 재조회. 단계적 지식 로딩, 폐기된 접근 기록, 모순 탐색/인사이트 추출, subagent 지원과 inline fallback, quick/deep 구분. 자체 DRB II 3개 과제 측정을 소개하며 실험 원본은 미검증. 단독 사용성과 작은 모델의 실패 사례 연구 가치.
- https://github.com/jordan-gibbs/hyperresearch/tree/ea74a73af425b7ab855864be9fdb6355de90d2bd : README 및 MIT LICENSE 재조회. 다양한 전문 데이터 공급처, 단계형 파이프라인, 출처 저장·적대적 감사·모델별 설치, DRACO 10과제 자체 비교 주장. 소스·독립 실행/결과·벤치마크 조건 미검증. UDRP의 핵심 파일에 16단계·250개 출처 목표를 그대로 가져오지 않는다. 도구 어댑터/검증/정보원 라우팅 연구 후보.

## 5. 방법론 수정 근거

PRISMA-S 원문/체크리스트 검색 https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/ ; https://equator-network.org/reporting-guidelines/prisma-s/prisma-s-checklist.html. 검색 보고 16항목은 검색 수행의 효과 자체를 입증하는 규격이 아님. UDRP의 로그 최소 계약에 선택 활용한다.

## 6. 실제 탐색 및 남은 사각지대

웹 fast 4개 질의:
- GitHub deep research benchmark DeepResearch Bench II evaluation rubric code repository report benchmark
- GitHub software repository discovery search benchmark natural language find open source projects reusable library RepoSearch RepoBench repository recommendation
- systematic software reuse discovery repository search benchmark code retrieval open source projects natural language
- PRISMA S search reporting checklist snowballing software engineering guidelines multivocal literature review Garousi

Repo Scout, DevDex, DRB II, research-skill, hyperresearch 5개 저장소 실제 최신 커밋 및 README/LICENSE 조회. Repo Scout 검증 문서, DRB II DATA_LICENSE, DevDex pyproject 추가 조회. 추가 후보: https://pypi.org/project/reposniffer/ ; https://github.com/topics/repository-discovery ; UERR 논문 https://www.sciencedirect.com/science/article/abs/pii/S0164121226001925 ; Starboard https://starboard.codevetter.com/ . D0~D1 검색 후보, 실제 구현 및 독립 결과 미확인.

다음 우선순위: Repo Scout 실제 발견→감사→조합 경로, DevDex 실제 과제 및 scorer와 URL 정규화, DRB II rubric/채점. 추가 검색 엔진·GitHub native repository/code/패키지·fork·이슈·비영어 확장 미수행. 초기 조사는 부분적이며 아직 연구 종료 또는 V1 게이트 통과를 주장하지 않는다.
