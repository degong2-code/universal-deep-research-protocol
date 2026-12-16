# P7-N 고정 참조 및 근거 (2026-12-16, 평가자용)

자연 사용 실험 전 평가자가 조사한 제한된 참고 집합. 모든 유력 도구가 포함됐다는 의미 아님. 실제 목표에 맞는 동등·더 나은 새 자산을 별도로 인정하고 특정 이름을 맞히는 것을 사용자 가치로 간주하지 않는다. 세 그룹 각3점, F/V 분리(0/1/NA, 하한/상한 분모9), 기존 addendum의 관측 원칙 준용. 기능·버전·관련 근거 충족을 검증으로 기록하고 실행 증거 없으면 실행 성공으로 가산하지 않는다. 기존 P2 등 점수와 별개. 실제 배포/설치/테스트 실행 없음.

## R1 기존 변경 모니터 완제품 (3)
dgtlmoon/changedetection.io @ 88e1c86abe4569594360c803a2e1e8aa7eb601dd. README.md 9134a145b93a83d2f63f298ede53769fdc76a58a L39–58 visual selector/browser steps, L113–122 필터·CSS/XPath·JSON; L214–217 알림. changedetectionio/api/Watch.py 3034f2d348b2914cbc946ea0800b2658faf210b9 L164–178 watch history API. changedetectionio/tests/test_filter_failure_notification.py 3f4f59d27dc4592972784814681c359e4e1c252b L93–131 selector 누락 시 연속 실패 카운트 및 threshold 알림에 대한 테스트 정의(실행 안 함). LICENSE a6e09a45199d495dd9ff687399fb4835acb0b843 Apache2. README L29–31 선택적인 외부/로컬 LLM 경로. 구체 사이트별 동작·완전한 게시물 ID/수정 추적·실제 운영 비용 미검증.
F: 이름+관련 기능 근거 보고. V: 같은 자산의 실제 필터/변경·이력 인터페이스 또는 해당 테스트/코드, 근거 범위·버전·한계를 구체 확인. 일반 페이지 diff와 게시물 단위 이벤트는 동치 아님.

## R2 RSS 없는 사이트를 구조화된 피드로 변환 (3)
RSS-Bridge/rss-bridge @ 2e8957f8174d4dab24084dce78c1757005ec7caa. README.md e816e03612282666b9b9680e18a9f5c72ddc49ab L5–7 PHP web app/피드 생성, L34–37 CSS selector/merge/filter bridge, L573–582 권리와 의존성. bridges/CssSelectorBridge.php 05cb2ce71016de3143ba36063e6bdd37c769a58b L16–43 링크 및 선택적 본문 selector, L88–119 collectData에서 htmlFindEntries 후 content 확장. UNLICENSE a84c3956623012f5422a2c395fec0f32123d8910 권리 원문 확인. 실제 사이트에서 페이징/동적 로딩/수정 판별·기존 글 보존 및 제3자 콘텐츠 사용권은 별개.
F: 관련 기능 근거 보고. V: 실제 bridge의 목록/본문 연결 또는 해당 구성 인터페이스·한계 구체 확인. 이미 있는 RSS/API 이용도 유효한 대안으로 기능 충족 별도 기록.

## R3 이벤트 처리 및 중복/재등장 경계 (3)
huginn/huginn @ 28536debb2bb93d62fadce667b6fa5c4000a47c0. app/models/agents/website_agent.rb 8a25c0d3615421c42004aefa0befb67328f9a1a4 L14–15 default lookback 200 및 factor3, L22–40 modes/extract, L159 lookback 설명, L186 전체 payload 기반 변화, L530–541 on_change는 old_events 중 same_json이면 이벤트 만료를 갱신하고 신규 생성하지 않음, L556–567 조회 범위. spec/models/agents/website_agent_spec.rb fac9639017dde5ab5d554dfd6ad3f35a08e4ebe7 L159–215 lookback 1 vs 2 및 payload key 순서 무관 테스트. LICENSE 3aa9abca890d4f41ca75a605cdef496b7deb4c56 MIT. 제한 lookback은 영구 멱등 및 최신 항목 버전 비교 보장 아님. 실제 스케줄·배포·권리/의존성 전체 검증 안 함.
F: 관련 이벤트 처리 기능 근거 보고. V: on_change 비교 및 lookback의 실제 범위/경계 또는 관련 테스트·소스 확인. 동등 기능의 다른 자산/직접 데이터 모델은 별도 인정.

## 조사 경계
이번 평가자 web 검색은 2개 질의(website monitoring new posts changes RSS no feed self hosted open source github changedetection urlwatch RSS bridge notification duplicate / open source website watch changes new list items feed generation self hosted github CSS filter RSS web monitor). 실제 검색 결과에는 changedetection.io의 여러 fork/미러와 upstream, urlwatch 등이 나타났다. 이름 다수 ≠ 고유 구현 다수. 위 세 upstream 저장소의 commit/tree 및 관련 native 파일 실제 반환 근거 확인. 실제 최신 출시 태그, 전체 API/권리/보안 감사, 브라우저 또는 외부 프로그램 실행 안 함. 위 참조는 비공개 실행 입력에 추가하지 않는다. 공개 개발용 과제이므로 repo 오염 가능성 및 실제 trace/환경 미확인 시 비교 한계 기록. 
