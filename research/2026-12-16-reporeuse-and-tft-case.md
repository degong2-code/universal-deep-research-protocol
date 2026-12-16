# 실제 재사용을 검증하는 연구 및 TFT 사례 — 2026-12-16

## 1. RepoReuse 신규 선행 연구

발견 경로: web search "software engineering reuse evaluation benchmark agent search existing code reuse implementation tasks benchmark code reuse before coding". 추가 검색: "TFT patch 19.2 December 15 2026 official teamfight tactics patch notes set 19 DPS simulator"; "TFT set 19 combat simulator damage item optimizer tftsimulator tftkit GitHub December 2026".
원 연구 https://arxiv.org/abs/2609.35357 (직접 열기 실패, 검색 메타데이터 및 저장소에 한정). 실제 GitHub 고정 SHA https://github.com/OpenDCAI/RepoReuse/tree/b71ff27794576f60c21b792f0ad6d96b212e7acf (2026-11-30). README와 Apache-2.0 LICENSE 조회. task dataset은 외부 Hugging Face, 권리/내용 미감사. 이 프로젝트는 외부 공개 자산 탐색이 아니라 이미 주어진 저장소 내 여러 세션의 코드 재사용 평가에 초점.

README는 15개 Python 저장소, 218개 과제 chain, 1090개 turn을 명시하고 원고 수정 중이라 현재 결과표를 기준으로 할 것을 안내한다. 결과표의 4개 모델 mini-SWE-agent 자체 실험에서 이전 자체 작성 함수 recall 98.8–100%, 실제 이름 기반 reuse 66.4–77%, assertion pass 90.9–92.2%. 발견과 활용의 격차를 보여 주는 후보 근거이나 독립 실행/재현하지 않았으며 모델 일반 성능이나 UDRP의 우위로 해석 금지.

| 원본 파일 | blob SHA | 확인 내용 |
|---|---|---|
| README.md | 6da71c3125f9103c6ea392e52a7e3b975c1c2b00 | 정의, 평가 환경, gold/null/oracle self-check, 제한 |
| LICENSE | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0 코드 |
| evalkit/reuse.py | a352cfafa128d35f228693814babd7a222d80499 | AST 이름 기반 참조 탐지, import만으로 재사용 인정하지 않음 |
| evalkit/score.py | b35ea0316404a283bd09034c7a020c66f28e2b2e | 읽은 줄 범위/target recall/line coverage/결측을 분리하는 코드 일부 |
| evalkit/tests/test_reuse.py | 725caffdf45bb4ff83c9cbcbe35e583b81e957b8 | 다른 모듈의 동명 함수 및 두 동명 메서드를 모두 일치로 세는 의도적 heuristic 명시 |

중요 제한: resolve_uses는 qualified name의 끝부분만 참조 집합과 대조. 따라서 다른 모듈에서 동일 이름을 가져와도 목표 재사용으로 기록될 수 있고, 실행되지 않는 참조와 실제 호출 성공을 구분하지 못한다. 이 한계는 실제 test_reuse.py에서 명시적으로 확인. README의 구조적 중복 C_dup은 현재 공개 scorer가 직접 출력하지 않는다. 원문 테스트 파일 읽기만 수행했으며 실행하지 않음. 논문 수치 및 전체 구현 감사 미완료.

## 2. UDRP 평가에 적용할 내용

발견 → 원문/구현 이해 → 구체적 채택 결정 → 실제 사용 → 수락 테스트 통과의 연쇄를 독립적으로 확인. 보고서에 이름 또는 코드 조각이 들어갔다고 실제 재사용에 성공했다고 판단하지 않는다. 원본 식별자(버전/커밋/경로), 호출·연동 근거, 테스트 및 적용 범위 구분. 같은 기능을 가진 별개 구현은 동일 자산으로 세지 않고 기능 동등성은 별도 인정.

평가기 자체의 최소 통제: gold (기준 증거와 테스트를 충족), null (내용/증거 없음), decoy (동명/오래된 버전/README 주장), unavailable (관측 불가). 단순 통과율과 실제 자산 활용을 구분하고 도구 로그를 보지 못하면 NA. 기존 REUSE_VALUE_RUBRIC의 평가 계약에 대한 보조 원칙이며 Alpha.1 변경 및 새로운 출시 기준 아님.

## 3. 실제 TFT 프로젝트 사례 재조회

별도 프로젝트 public repo degong2-code/tft-theorycraft-engine HEAD b10aeaca806c38cc07af3e1bce0a629577f62cf8. 읽기 전용. PROJECT_CANON, CURRENT_STATE, external-project-survey, core-engine-audit-03/04, patch_anchor_audit.py 직접 조회. 이 기록은 UDRP 독립 실험이 아니라 기존 연구 자산의 적용 성과를 재검토한 개발 사례다.

- 이전에 발굴한 calebyhan/tft_rl MIT 코드의 실제 활용: [run 49697726254](https://github.com/degong2-code/tft-theorycraft-engine/actions/runs/49697726254), job 153087064720 재조회 success. 실제 DPS_AUDIT 로그에서 8개 후보→120 조합→112 합법/8 제외, 2개 fixture 공격자, 3 seed, 10초, 890회 총 실험 PASS, 210개 역순 검사 차이 0, 중앙값 2.719ms 및 p95 5.937ms. historical starter fixture와 인위적 더미라는 로그의 명시적 범위. 19.2 실제 전투/기대 순위/제품 성능 미입증. 현재 UDRP 채팅에서 외부 실행을 새로 시작하지 않았다.
- 실제 최신성 검증: [run 49698730823](https://github.com/degong2-code/tft-theorycraft-engine/actions/runs/49698730823), job 153090439357 재조회 success. 5개 테스트 및 네 과거 build의 네 필드 모두 이전 값(16/16); 목표 필드 0/16. 19.2 실제 데이터 미확보 및 제품 출시 차단. 현행 데이터 원천을 확보해야 한다.
- 실제 원본 재조회: Carson set19 commit f04d3276e695eebd4fe7f57f826f0dc1402fb978, builds/index.json c0dfe1510acb52d280a202af68b931990696c54e(19.1~19.1c), timing.py 080a9dd2b887cb9adeaa6f87d1d95c4dfb7a97e6(타이밍 모델 30Hz); tft_rl LICENSE a4cbf3dd85a6bfee5ddf7e4ba2de0ea8a5e8d13e MIT; tftkit sets/set19.py fcedf9d14a9a9cca84d01337243662fcaa19c3dd(공식 카탈로그와 보완 데이터의 역할 분리). Riot 19.2 공식 게시일 12/15 UTC 검색 응답 확인, 직접 본문 open 실패. 게임 서버 빌드/권리/정확도 미검증.

이전 연구를 재활용함으로써 완성 엔진 재작성 전에 실제 조합 탐색·시드·로그 활용 가능성을 확인한 사례(D3, 해당 fixture만). 독자 개발 대조군의 동일 수락 조건·총 공수 측정이 없으므로 절감률/우월성/전체 기능 충족률 N/A. 별도 프로젝트 제품이나 소스 변경 없음. 외부 코드 및 게임 데이터 복제 없음.

## 4. P1 공개 회귀 과제

TFT 사례를 P1으로 정리하되 이미 연구에 사용했으므로 holdout으로 인정하지 않는다. 이전 실제 작업 및 공개 기준을 실험 수행자에게 제공하지 않는다. 기준일 2026-12-16 동결. D3의 실제 작업은 평가자 근거이지 새 실험자가 실행했다는 증거가 아니다. 독립 A/B/D 결과는 아직 없음.
