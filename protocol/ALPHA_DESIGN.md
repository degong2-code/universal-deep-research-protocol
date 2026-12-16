# Alpha 0.1.0-alpha.1 — 근거와 실험 경계

최종 제품의 첫 실험용 단독 실행본. 헌장 변경 없음. A/B 독립 결과를 아직 얻지 못했으므로 기존 감사와 관측된 탐색 실패를 기반으로 선제 제작했다. Baseline을 본 뒤 유리하게 초기 규칙을 조정하는 일을 방지하기 위해 이 버전을 먼저 commit에 동결하고 나중에 새 버전으로 개선한다. Phase 2와 Phase 4 병행이라는 일정 조정이며 평가 기준/출시 조건 완화가 아니다.

| 규칙 | 근거 및 대응 가설 |
|---|---|
| 목표/하위 문제/내장 기능/도구 확인 | Repo Scout 분해, Tool Scout native feature audit, H01 |
| 여러 탐색 축 및 정보원 자체 발견 | ECC, Find Everything, GitHub route 실측, H02/H08 |
| 원문/구현 감사와 증거 수준 | Prior Scout, DevDex provenance, QUALITY_POLICY, H03 |
| 발견→추적→공백→추가 탐색 | Snowballing, Search First gap check, hec-ovi 반례, H05 |
| 완성 제품·다대다 조합·재사용·직접 개발 | Repo Scout composer 한계, Search First 도입 비용, H04 |
| 기존 기록의 freshness 및 지식 계승 | research-skill, H06 |
| 동일 조건 비교 및 독립 검증 | Prior Scout 비교 결과, DevDex/DRB II/BrowseComp, H07/H09 (개발 규격, 실행본에는 넣지 않음) |

근거 원문과 pinned commit: ../research/2026-12-16-implementation-audit.md, ../research/2026-12-16-search-routes-and-evaluation.md, ../research/2026-12-16-seed-evidence.md. 외부 소스의 문구를 그대로 복제하거나 프로그램을 설치한 것이 아니라 확인한 개념과 자체 요구사항을 한국어로 통합했다. 원본 데이터/코드의 재배포 권리는 별도 판단한다.

의도적으로 제외: 고정 검색 개수/다수 agent/특정 CLI·API/특정 디렉터리 강제, 무조건적인 adopt 우선, star 기반 배제, 전수 검색 주장, 자동 외부 실행, 가상의 성능 수치. 도구 없는 경우에도 제한적 분석을 하도록 명시했다.

정적 QA 항목: 단독 파일, 외부 필수 링크 없음, 목적·권한·도구 제한·직접/부분/인접 탐색·구현 감사·연쇄 탐색·권리·다대다·종료·실행 결과 계약 포함. 실제 모델이 이를 준수하는지 검증하는 것은 별도 D군 실험이다. 본문 규칙을 읽고 답변하는 자기 점검은 독립 검증이 아니다.

다음: P2 A/B/D 동결 입력으로 독립 새 세션 실험. 이후 규칙별 ablation 및 복수 과제. 사용자가 독립 실험을 제공하기 전까지 Baseline=BLOCKED(환경), D=NOT_RUN, G0~G11=NOT_RUN. Alpha는 연구용이며 Validated Release가 아니다.
