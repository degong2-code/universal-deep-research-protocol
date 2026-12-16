# 검색의 추가 가치 및 실패 진단 — 2026-12-16

RES-01/EVAL-01 부분 진전. 기존 Alpha.1의 변경은 하지 않는다. 독립 A/B/D 실행과 별개로 기존 연구를 추가 확인했다.

## 확인 근거와 전용 한계

1. Diagnosing Search Behavior and Failure Modes in Long-Horizon Search Agents (2026-08-03 preprint), https://arxiv.org/html/2608.01913v1 , §§4.2–4.4 실제 HTML 본문 부분 확인. 830개 공통 과제/6개 agent의 분석에서 검색 회차별 새 관련 근거를 추적한다. 저자 보고상 77.5–93.6% 회차가 새로운 근거를 추가하지 않았고, 6개 agent 중 5개에서 retrieval gap이 오답의 주요 원인이었다. 검색 방향 자체가 틀린 경우와 관련 문서까지 접근했지만 정답 근거를 놓친 경우, 근거를 확보하고도 활용하지 못한 경우를 구별한다. 6개 agent의 recall/정확도 상관은 기술적 결과이지 인과 증명 아님. 단답형 및 relevance-label 벤치마크의 결과를 개방형 개발 자산 발굴에 그대로 일반화하거나, 모든 연구를 20회 검색으로 제한하지 않는다. 독립 재현 및 코드/데이터 감사 미수행.
2. Boetje & van de Schoot, SAFE procedure (2024-03-01), https://doi.org/10.1186/s13643-024-02502-7 , https://link.springer.com/article/10.1186/s13643-024-02502-7 본문 Phase 2/3 확인. 핵심 논문 발견 여부·최소 심사량·새 논문 발견 중단 등 복수 조건, 다른 모델로 남은 집합 재정렬. 이 방법은 확보한 유한 문헌 집합의 screening에 대한 것. 공개 웹 전체의 recall을 보장할 수 없고 10%/50건 같은 수치를 이식하지 않는다.
3. Callaghan & Müller-Hansen (2020-11-28), https://link.springer.com/article/10.1186/s13643-020-01521-4 초록 및 방법 일부 확인. 남은 유한 후보의 무작위 표본으로 recall 목표의 미달 여부를 판단하는 통계적 종료 방식. UDRP의 열린 검색 공간에 알려진 모집단과 무작위 표본이 없으므로 동일 confidence 보장 불가. 고정 snapshot을 이용한 별도 진단 실험에는 참고 가능.
4. https://doi.org/10.1016/j.infsof.2020.106294 초록 및 서론 확인. 3개 기존 SLR에서 DB 검색과 전후방 인용 추적을 혼합하는 전략 비교. 개방형 개발 연구에는 검색+연쇄 탐색 조합의 근거 후보로 사용. 외부 코드 실행 없음.

## 진단 규격 후보 (검증 후 채택)

| 실패 유형 | 진단 질문 | 다음 탐색 행동 |
|---|---|---|
| 방향 실패 | 현재 검색이 올바른 기능/기술의 생태계에 진입했나? | 가설·용어·해결 형태·언어·정보원 변경 |
| 마지막 단계 실패 | 유력 자산은 찾았는데 결정에 필요한 파일/조건을 찾았나? | tree, source, branch, issue, test, 버전 직접 조회 |
| 활용 실패 | 근거가 있는데 실제 요구 충족·제약·재사용 판단에 반영했나? | 추가 검색보다 근거 대조·조합·반례 점검 |
| 중복 탐색 | 새 자산/주장/반례/불확실성 감소가 있는가? | 이미 시도한 동등 질의 반복보다 새로운 경로 선택 |
| 도구 제한 | 접근/색인/검색 예산 제한을 성공 또는 부재로 오인했나? | 대체 접근 후 제한과 잔여 위험 보고 |

실제 연구 도중 관측 가능한 신호와 평가자만 알고 있는 참조 정답을 분리한다. 마지막 단계 실패와 활용 실패를 확정하는 데 필요한 정답이 없으면 진단 가설로 둔다.

H10: 하위 문제별 새 의사결정 근거를 기록하고 실패 유형에 맞춰 탐색을 전환하면 같은 예산으로 발견·활용이 개선될 것이다. H11: 종료 직전 독립 탐색 축을 검토하면 가짜 포화가 줄어들 것이다. 검증 전 확정 규칙 아님.

측정 후보: 회차별 신규 고유 자산, 신규 검증된 중요 주장, 해결/변경된 하위 문제, 새 반례, 중복 질의 및 실패, 실제 비용(관측 가능 항목만). 신규 자산이 없어도 버전이나 권리의 확인, 반증 및 통합 불확실성 감소가 있었다면 유효한 회차다. 정답 기준 recall과 실제 결정 개선을 별도 기록한다. 모든 회차가 무언가 발견해야 한다는 강제는 금지.

## 연구 종료 판단

충분성·비용·차단을 구별한다. 중요한 미해결 문제가 있고 유의미한 대체 경로가 있으면 추가 탐색을 우선한다. 검색 결과가 반복되는 경우 동일 경로의 포화일 수 있으므로 다른 경로를 검토한다. 예산 소진·접근 차단은 완료가 아니다. 열린 웹의 전수율/통계적 confidence를 제공하지 않는다. Alpha.1에 이미 있는 종료 원칙의 구체화 후보이며, 다음 버전 전환은 비교 결과 후 판단한다.

## 실제 검색 기록

웹 질의 6개: software engineering systematic literature review stopping snowballing search saturation marginal value search strategy evaluation Wohlin; information retrieval active learning stopping criteria systematic review recall confidence stopping rules; AI deep research agent search planning evidence gaps information seeking benchmark search strategy query reformulation 2026; AI coding agent long running projects handoff context memory AGENTS.md skill checkpoint open source github context engineering; site:anthropic.com engineering effective harnesses long-running agents progress file initializer agent; AGENTS.md official specification cross agent instructions agents.md. HTML 원문 관련 부분 직접 열기. P3에 관련된 공식/저장소 자료는 별도 reference에 기록. 논문 전체 정밀 감사, 실험 재현 및 다른 검색 도구를 이용한 독립 비교는 미수행.
