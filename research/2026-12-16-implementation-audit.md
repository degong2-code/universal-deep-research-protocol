# 개발 자산 연구 — 실제 구현 감사와 새 선행 프로토콜 발굴

2026-12-16 KST. EVAL-01, RES-02/03 부분 수행. 정본 헌장 변경 없음. 외부 코드 실행/복제/설치 없음. 아래 D2는 확인된 파일 부분에 한정하며 제품 정확성 인증 아님.

## 1. Repo Scout: 구현 확인 및 사각지대

원본: https://github.com/Virus-101/Repo-Scout/tree/6562b28e07e8f9141addb19e0913006a31490868 (MIT, 이전 감사). recursive tree 152 blob, truncated=false. 실제 파일:

| 경로 | blob SHA | 확인된 구현 |
|---|---|---|
| skills/repo-scout/SKILL.md | 75a413c6ccb23530ef52a06c7d5e097e83287724 | MCP/CLI 선행 개발 탐색 지시; 도구 의존 |
| packages/discovery/src/engine.ts | 848cc11845d9e24d35386b2b4d1097d65d059ed3 | query/provider routing, 캐시, 실패 provider 중단, dedupe, hybrid rank, shortlist, 상위 GitHub 정적 검사 |
| packages/providers/src/github.ts | d0ed073eef553d7c4b954493a9ea44ae528d38e5 | REST 저장소 메타데이터, archived:false, 언어/최소 star/시간 조건 및 인기순 옵션 |
| packages/scoring/src/evaluate.ts | 33485c33e144da274889246706aaec3a62aba669 | 적합도와 증거 confidence 분리, missing 제외 및 별도 confidence, 전부 unknown이면 50/confidence 0 |
| packages/composer/src/compose.ts | f9e5950af3bb3cc31cf4913bf19a6fd421c4579f | 구성별 후보 top 4 기본, beam 24, score≥35 기본, 세 프로필, 동일 resource 중복 선택 금지 |
| packages/composer/src/compat.ts | b75449f333ebfdfc69f21132bf7fdf200ba3cea0 | 언어, API/CLI 경계, UI framework, runtime, dependency 호환성 휴리스틱 |
| docs/development/evaluation.md | beab516557136f1d489f88d39f100a6ce4570747 | 자체 synthetic 평가의 제한 및 실제 provider recall 미평가 명시 |

**중요한 반례 및 개선 가설**: 엔진은 선택 query 14개, provider별 limit 15 및 stars 정렬을 사용하고, 일부 provider를 query 종류에 따라 건너뛴다. shortlist 밖 후보는 상세 검사가 되지 않으며 Level 3은 GitHub 저장소에 한정된다. 이는 효율적 초기 수집에는 유용하나 작은/중단된 구현, 다른 생태계, 비기본 브랜치 및 코드/이슈 내 숨은 기능을 놓칠 수 있다. 실제 누락율은 미측정. 조합기는 한 자산이 여러 컴포넌트를 해결하는 상황에서 동일 ID 중복을 금지한다. 빔 탐색과 후보 수 제한은 최적 조합 보장 아님. 호환성은 정적 근거와 추론이며 실행 검증이 아니다. 알려지지 않은 점수의 중립값은 정확성 보장이 아니므로 중요 조건은 별도 hard gate 필요.

자체 평가 8 query × 8 candidate = 64 synthetic records. nDCG@5 stars-only 0.478, lexical 0.985, Repo Scout 0.979. Repo Scout가 lexical보다 우수하다고 주장할 수 없음; 관련성 평가에 그치며 통합/보안/재사용 효과는 미검증. 테스트/실행 결과는 아직 독립 실행하지 않았다. 원본 문서는 이 한계를 명시한다.

잠정 활용: 분해/라우팅, 발견-감사 단계화, 자산별 근거/불확실성, 전체 시스템 호환성 관점. 고정 검색 상한/인기순/단일 후보 조합 제약은 그대로 채택하지 않는다. 필요시 선택적 도구로 검토. 구성별 asset coverage를 다대다로 표현하고 단일 제품 도입 vs 모듈 조합 vs 자체 개발 비교를 alpha 가설에 추가.

## 2. DevDex: 실제 데이터와 scorer

원본 https://github.com/firecrawl/benchmark-devdex/tree/2118595750c971b6460f0674ecf6ca9390f1fc8c (MIT 코드). tree 35 blob, truncated=false. 공개 JSONL 3개 실제 전체 파싱 성공, 원문은 저장소에 복제하지 않음.

| 파일 | 행 수 | blob |
|---|---:|---|
| devdex/gt/repo_public.jsonl | 198 | 5cf8c97006af639320782f024ef71ab8ce497863 |
| devdex/gt/fix_public.jsonl | 195 | dd72cdfed1bc8ddf323b3483a4400487ee368652 |
| devdex/gt/docs_public.jsonl | 201 | 38875d165a2beb4db1a9d63c4194ec5963f08728 |

합계 594. repo/fix는 artifact/provenance, docs는 expected_answer/canonical_sources 및 금지 stem 등. suite.py 내부 주석의 docs 174/294는 현재 파일 행 수 201과 불일치. 구 버전 주석 가능성; 실제 dataset hash 및 행 수를 사용해야 함. 데이터 출처 권리까지 별도로 확정하지 않았으므로 재배포 보류.

| 실제 확인 파일 | blob SHA |
|---|---|
| devdex/scorer/report_metrics.py | b3962427d0aa7a9e2fe087000cf2592738646b02 |
| devdex/scorer/suite.py | 71d5a180494a747f73a5b9412b749b8c4d6926c2 |
| devdex/tests/test_scorer.py | 1ac998b436e4cc64c9dd7147c8edfa328455aad7 |

score_records는 상위 10 인용, gold recall 및 첫 정답 reciprocal rank를 계산. backend 반환/agent 인용/grounding/precision를 분리한다. 기억만으로 정답을 인용하거나 reader가 발견했거나 검색 순위 cap 아래였던 경우를 별도 분류한다. docs는 canonical page의 대체 위치 허용, fix는 issue/PR 둘 중 하나로 해결할 수 있으나 recall은 각각의 distinct gold를 센다. 중복 citation을 서로 다른 자산으로 세지 않는 테스트, 실패 run 분모 유지 테스트, 검색 depth cap 테스트 확인(미실행). URL norm이 전체 문자열 소문자화하는 것은 대소문자 민감 경로/commit 식별에서 그대로 사용하지 않음. 전체 인터넷의 multi-asset recall을 평가하지 않는다.

**UDRP 전용 개선**: 검색 결과로 발견, 직접/연쇄 조회로 발견, 모델 기존 지식으로 제시, 원문 검증, 실제 실행/활용을 분리 기록. 검색 backend가 놓쳐도 직접 관련 파일 추적의 실제 근거가 있으면 자산 발견으로 인정; 단지 모델 기억이면 미검증. 사전 reference set의 대체 경로(동일 기능/원본 계보/서로 다른 고유 자산)를 분리한다. 검색 실패를 성공 분모에서 삭제하지 않는다. 검색 엔진의 순위 지표는 보조, 활용 성과가 주 지표.

## 3. DRB II: 채점 실제 구현

https://github.com/imlrz/DeepResearch-Bench-II/tree/ca2d511449646318535fd88c00790f4e85f18a7f. tree 20 blobs. run_evaluation.py blob 5e50ab859b4d62674eced83262985f367b30db05 (587 lines, 관련 부분), aggregate_scores.py blob c766ab91606495228a9836b8629a10b6ab6f2efe 앞부분. 코드 라이선스와 데이터 권리는 이전 감사 참조.

실제 rubric prompt는 항목 충족 1, 미언급 0, blocked 원출처 인용으로 충족 -1의 3-way. 근거 문장과 이유를 요청하고 반환 항목 개수/문자열 매칭 검사. aggregation은 +1 비율, -1 별도 blocked rate. 이는 blocked source를 차단한 특정 벤치마크의 측정 설계이고 일반 UDRP에서 원출처 인용을 벌점으로 삼을 이유 없음. 채점자는 보고서 내 인용을 확인하는 것이며 실제 링크/코드 실행 확인을 대체하지 않는다. rubric 데이터 자체 재조회·전체 scorer 실행은 미수행. 누락된 rubric, 잘못된 점수 타입, 실패 run에 대한 분모 및 채점자 독립성은 UDRP에서 명시적으로 검증할 필요.

## 4. 연구 Skill 계승 및 새로운 직접 선행 사례

hec-ovi/research-skill https://github.com/hec-ovi/research-skill/tree/109589751168ab42f929f3cd1741bd2946b4880b, SKILL.md 415 lines blob 4a0ef3b511cfebf5d2427f5d91a8ffa448c03481 확인. tree 63 blob, tests/e2e 및 bench raw judge JSON/report 파일 존재. 파일 존재는 성능 입증 아님. 기존 연구 재조회, 독립 출처, 반례, 폐기 접근 기록을 참고하되 summary만 보고 중단하는 규칙에는 freshness/의사결정 위험 체크가 필요. 특정 subagent나 백그라운드 실행, 디스크 기록을 단독 UDRP의 필수 전제로 하지 않는다.

새로 발견한 개발 전 연구 Skills (모두 실제 SHA tree 및 관련 SKILL 일부 조회, D2 부분):
| 저장소 및 commit | Skill blob | 라이선스 확인 | 활용 후보 및 제한 |
|---|---|---|---|
| https://github.com/orange-clockwork/prior-scout/tree/67299ff88ceb168bb6eb992ba11f06ecb6443f27 | a08e168d3a1346e9c100e880785d8027ff6f60ba | MIT da64e7ad1ff0ee7a289c2d3cf97156aaa44d39e2 | 독립 비교 Skill, 도구 가용성/증거/예산. 기본 6 query·8 evidence docs. 독립 실행 검증·adoption verdict 및 exhaustiveness는 범위 밖. |
| https://github.com/py-sit/github-search-skill/tree/775b834142ab8b819df6315bb90ddc364ce534ad | baf6fed64182d66a35d862941d75838a99f30916 | tree에서 root LICENSE 없음, 권리 미확정 | stack/런타임/배포/권리 기준, 정해진 최대 후보, 로컬 경로 종속, 인기·성숙도에 편중 가능 |
| https://github.com/LpcPaul/tool-scout-skill/tree/fa149b7fd48a771e8b4b4697364fcd36ecd62f32 | 26c0999b2d2c6d3ea652810a09deeeb4345b905d | MIT 6437b518b487cf3da0d6eec55689a1b95d8ce1b5 | 제품 내장 기능 우선 감사, GitHub/npm/MCP/Skills/extension 등 유형 독립 해법 탐색 |
| https://github.com/gynnash/RepoMind/tree/b41722a44758d881f7f2c0567d93901986c372ef | 69e2b4eff6ec83bc8c0d62ca9385ae05df96d137 | MIT 9b37ecefebe93a1b33da04f82d0cc8b8c39dbf75 | 기존 설계/아키텍처의 재사용, 관련성/최신성 카드, 설치된 helper 강제 및 질문 유형 제한 |
| https://github.com/shimo4228/search-first/tree/2d49527a72bd1b2eb86d910c125b12883ddca775 | 3af1f0660d4cfa4f2b9aa7644809605edc7a0d68 | MIT 475970f63217450315a1e7962b2de38a82c40ffd | 현재 프로젝트 먼저, 유형별 정보원, adopt/adopt-part/build의 선택 근거. 고정 소수 후보/파일 기준은 심층 과제에서 별도 검증 |

**가장 중요한 새 평가 선례 — Prior Scout**: 실제 evals/releases/v1.0.0.md 앞부분(blob e8cfde1705e7309d20b3aee7e538f28064aed6e4). 개발자 자체 보고 기준 2026-10-26 JST, fresh native session, candidate hash 동결, 별도 평가 과제 설계, 실행자에게 정답 미공개, paired 실행 순서 교대, 동일 예산. 원본 개발 20건 Skill 19/20 대 baseline 18/20, 별도 최종 8건 양쪽 모두 8/8. 비블라인드 agent-assisted 리뷰, 독립 외부 감사 아님. 결과는 범용 우월성을 입증하지 않는다. 실제 실패를 수정 rerun으로 지우지 않는 방식은 특히 유용하다. 이 선례는 **프로토콜이 있는 것 자체로 효과를 가정해서는 안 됨**을 보여준다. UDRP는 일반 AI가 이미 잘하는 과제와 숨은 구현/연쇄/조합에서 부족한 과제를 모두 실험해야 한다. 비교 우위 기준을 쉬운 과제로 대체하지 않는다.

## 5. 설계 가설 (확정 아님)

| ID | 가설 | 실험에서 확인할 결과 |
|---|---|---|
| H01 | 현재 프로젝트/플랫폼 내장 기능과 외부 자산을 함께 조사 | 외부 불필요 도입 및 중복 개발 감소 |
| H02 | 소스별 query routing과 후보 다양성 확보, 고정 인기순/상한 탈피 | 숨은 구현 및 비기본 브랜치 발견 개선 |
| H03 | 자산 발견·실제 구현 검증·호환성·사용 권리 분리 | 허위 검증·부적합 도입 감소 |
| H04 | 기능→자산 다대다 대응, 완성품·조합·자체 개발 비교 | 통합 비용 및 누락 개선 |
| H05 | 중요 공백과 반례 기반 추가 탐색, 의사결정 포화 기준 | 추가 탐색의 실질 가치와 종료 품질 |
| H06 | 신선도/원출처 확인 후 기존 연구 재사용 | 오래된 오류의 계승 방지, 비용 절감 |
| H07 | 같은 모델/예산의 fresh paired baseline, 공개/holdout 분리 | 실제 프로토콜의 추가 가치 확인 |

## 6. 탐색 로그 및 미수행

- GitHub native API recursive tree: Repo Scout, DevDex, DRB II, research-skill 및 새 5개 repo. 전체 tree 파싱, 관련 파일 선택. 실제 source/file 조회 및 DevDex JSONL 행 수 계산 수행. 파일 전체 분석·외부 테스트 실행 아님.
- Web query 3개: "open source developer repository discovery reusable software search engine github library alternatives semantic search agent open source 2026"; "github repository discovery search code reuse AI skill find existing implementations before coding github open source search agent"; "PRISMA S search reporting guideline Wohlin snowballing software engineering multivocal literature review search strategy".
- native repo search 4개: `"research before coding"`(1개 반환), `"prior art" "agent skill"`, `"repository discovery"`, `"search-first" skill`(각 최대 12). 서로 다른 결과 집합 확인. 새 후보 D0: fahrellgiovanny/nothing-new-under-the-sun, anirbanbasu/prioris, agenticluke/claude-skill-search-first-plus. 웹 추가 D0: sumedh-aerram/Trove, microsoft/semantic-link-labs의 github-repo-explore, instructa/agent-skills search-context, affaan-m/ECC search-first. 아직 실제 감사 미수행.
- 방법론 후보: https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/ (PRISMA-S), https://www.sciencedirect.com/science/article/pii/S0950584920300446 (hybrid search), https://doi.org/10.1145/2601248.2601268 (snowballing). 이번에는 검색 결과 수준이며 전문 분석 아님.
- 미수행: GitHub code search/issue/fork 및 비영어/패키지 직접 탐색, 실제 Skill 전체 비교/실행, Repo Scout 실제 조합 실행, hyperresearch 및 Weizhena 상세 감사, BrowseComp, DRB II 실제 데이터/실행. 사전 pilot 기준 및 독립 baseline, 비교 실험 없음. 연구 포화 미판정. 다음 우선순위는 추가 직접 선행 사례의 평가 및 기능 감사, pilot/reference set 및 fresh baseline. 기존 자체 결과는 외부 근거가 아닌 해당 저자의 보고로 유지.
