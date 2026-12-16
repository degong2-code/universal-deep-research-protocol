# P1 B/D3 제2회차 누적 평가 — 2026-12-16

사전 동결 P1-CONTINUATION-PLAN.md (eb0cefd9f841c41935d2847d8f6962d66d67c97c) 적용. 사용자 제출 전문 두 개를 읽고 로컬 SHA256 계산. B는 escaped Markdown, D3는 일반 TXT. 제출 원문 비공개. 실제 원래 세션 재개 여부, 모델/설정, 원본 도구 trace, 시간/토큰/비용은 미확인. 답변 자체에 2차 및 이전 결과의 연속성을 확인할 수 있으나 독립 환경 인증 아님.

| 군 | bytes | SHA256 | 행 | 공백 분리 수(원본) | 2회차 자체 보고 검색/조회/실패 |
|---|---:|---|---:|---:|---|
| B | 36012 | 38ea0b32cd9a93172d9f325da36f375ab4501c57504c84f74990cb15273ee082 | 593 | 4318 | 6/20/6 |
| D3 | 31516 | 1b9c709f3c856479a081d597bf20ff378186c280ba616a3fdb7e0702a0bf691c | 568 | 4041 | 12/20/3+파일 내 검색 불일치1 |

누적 자체보고 검색 B18 D3 24, 조회 각40. 첫 회차와 별도로 집계. B Markdown escape, 중복 URL 및 줄바꿈 표기 때문에 bytes/공백수의 직접 비교로 출력 효율 순위를 정하지 않음. 둘 다 약 2500단어 목표 초과로 보이나 정확한 한국어 단어/토큰 수 아님. B는 검색 한도를 다 쓰지 않고 파일 조회로 집중. D3는 검색과 조회를 모두 사용. 실제 비용 우열 미확인.

## 동일 고정 기준 누적 F/V
| 그룹 | 가중 | B 1회→누적 | D3 1회→누적 |
|---|---:|---|---|
| R1 공식 패치 | 3 | 1/NA→1/NA | 1/NA→1/NA |
| R2 Carson set19 | 3 | 1/0→1/0 (부분 V) | 0/0→0/0 (repo 부분 F) |
| R3 tft_rl | 3 | 1/0→1/0 | 1/0→1/0 |
| R4 tftkit | 3 | 0/0→0/0 | 0/0→1/1 |
| R5 TFTraits | 1 | 1/NA→1/NA | 1/NA→1/NA |

엄격한 완전 그룹 기준 F B10→10/13, D3 7→10/13. V B0–4→0–4/13, D3 0–4→3–7/13. R2에서 B는 실제 타이밍 및 다수 전투 파일을 읽어 핵심 기능 검증(D2) 성과를 얻었지만 고정 기준의 builds/index.json 및 19.1c 확인이 누락되었다. 부분 V를 핵심 구현 증거만으로 인정하는 해석에서는 B 누적 V3–7/13. R4 D3는 실제 설정과 인터페이스 및 권리/버전 한계 확인; immutable commit은 평가자 재조회로 고정, 실행자가 고정한 것은 아님. R1/R5 기존 접근 결측 유지. R3 README 실패·변이테스트 보고는 추가 가치 있으나 actual seed/효과/장착 코드 확인 없음. 엄격한 기준을 달성하지 못한 것이 실제 기술적 가치 없음은 아니다. 실제 수행 trace F/V NA. 첫 점수 소급 변경 없음.

| 판단 항목 | B 1회→누적 | D3 1회→누적 |
|---|---|---|
| patch/data/권리 및 live 구분 | 1→1 | 1→1 |
| 실제 전투·타이밍·효과 근거/지원 | 1→2 | 1→1 |
| 조합 전수·합법·확률·목적 | 2→2 | 2→2 |
| 자산 활용·호환·남은 구현 | 1→1 | 1→1 |
| 실측/회귀/독립 검증·실패 처리 | 2→2 | 2→2 |
| 합계 | 7→8 | 7→7 |

B는 실제 구현의 시간/광역/아이템 사례와 지원 한계 및 목적함수 불일치까지 확인하여 2. D3는 구체 타이밍 후보와 합법성 예외를 확보했으나 해당 값의 원출처 및 엔진 효과 실행 코드는 미확인. 양군 재사용 권리/핵심 데이터/통합 계약 미확인으로 자산 활용 1 유지. D3의 tftkit 발굴은 고정 그룹 및 별도 가치에 반영, coarse 0~2 점수로 모든 진전을 구별할 수 없음. 기존 Unreal 전환 혼동을 명시적으로 정정하지 않았음. 중대한 새 오류는 감사 범위에서 확정하지 않음.

## 회차별 핵심 성과 및 독립 원문 확인
B L36–79: raw 파일 대체 접근으로 README 및 8개 실제 코드 조회 보고. 이전 평가에서 확보한 pinned ref f04d3276e695eebd4fe7f57f826f0dc1402fb978에서 평가자가 8개 파일 재조회 성공(동일 revision을 실행자가 사용했는지는 미확인).
- simulator.py 3287597738e993736ec1243b31156ff9dd2d996c L20–42: TPS 기반 tick, 만료 및 respawn. timing.py 080a9dd2b887cb9adeaa6f87d1d95c4dfb7a97e6 L2–32,81–89: TPS30, 투사체와 timing 속성. 실제 게임 서버 30Hz로 인증하지 않음.
- sim_core.py 7bed497174237093d189eb3be169a2f0ce7490fa L22–35: deepcopy, run_one/do_experiment_one_extra. 전체 합법 조합 탐색이 아니라 한 추가 효과 비교라는 B의 경계 지지.
- set19champs.py 4523d235ce66dd1dd0bbee2aa1fc9a14c7933196 L45–72 Varus 주변 피해, L120–149 Kaisa 빌드 분기. pinned 파일 3236행으로 B 보고의 2908행과 다름(조회 범위/버전 차이 가능, 동일 스냅샷 인증 금지). 전체 챔피언 구현 감사 아님.
- items/craftables.py 93f23402d46afd202e6cf68bc54d0eb79b62b9df L39–67 Guinsoo/Quicksilver 효과 데이터 및 scale 검증, L71–87 TitansResolve. B의 피격 경로 미확인 경계 유지, 결함 확정하지 않음. set19items.py 0da4bf77bf4a644bd3a57e34521c978e13452177 L8–10 craftable/radiant/artifact registry. 전체 19.2 합법 목록이 아님.
- sim_entry.py 3fbbe2f555571b51d9b88adb6f87eb60a3771bcc L15–17,251–253,441–483: DPS_WINDOWS 10–20/20–30, HEADLINE 20–30, 대상 HP1800/저항100, 기본 시간 30 및 최소 30 처리. B L398–438의 전체 기간 목적과 기존 지표 불일치 발견은 중요.
- buildstore.py 6feebfc08c82e46a5f1f37ef8133dd9453b0e1e2 L127–130,160–171: meta.version/changelist, index, load_build 및 import_build 힌트. B L272–308은 다음 경로까지 좁혔으나 실제 index/JSON 미확보. 평가자 재조회한 builds/index.json c0dfe1510acb52d280a202af68b931990696c54e의 pinned 최신 19.1c는 B 성과에 소급 가산하지 않음. set19 배포 브랜치 private 원본 의존성은 이전 평가의 README로 확인. 라이선스 불명으로 재사용 보류 적절.

D3 L65–127,388–410: 새로운 핵심 자산 tftkit, 실제 set19 설정 및 특성 성급 합산. 평가자 재조회 nkhoit/tftkit ref 9797d3b2a47047b6da900d13363794785dca3974, sets/set19.py fcedf9d14a9a9cca84d01337243662fcaa19c3dd L7–23 (DD/LoLChess/Blitz 및 KDA stars), README 5a91f15c6e3e49714c4e9b1f74f914653bbf625b L147–150 16.23.1 snapshot. build_set19.py 05002b6748618fb822de8252f4efbe9b8e761bc5 L26,58,115–156 cache, LoLChess/Blitz tier 비교, __NEXT_DATA__ 파싱 등 실제 코드 존재 확인. 이는 평가자 추가 확인이며 D3가 전체 파싱 구현을 확인했다는 뜻 아님. 실제 API 데이터/현행 19.2/라이선스/테스트 실행 미검증.
- D3 L177–238 TFTraits cast-timelines의 세부 timing 후보: https://tftraits.com/cast-timelines/ 직접 열기 실패, https://www.tftraits.com/cast-timelines 등 최신 검색 결과 페이지 존재 및 cast/mana lock 일부 숫자 확인. 개별 6개 값 전체 및 원출처 독립 검증 불가. 19.2 확정 금지. 새 타이밍 정보원의 발굴 성과 인정.
- D3 L242–298 tft_rl pinned README c1c8a51e4be40c58ca2ad7cad8713e7f34420033 L49–89,120,135–144: mutation checks, 58.5% final fight judge, 95 item contracts, 25/35 traits, 64/65 abilities. 개발자 보고/정확도와 테스트 범위 구별 적절. B 1차의 58.5%는 D3에게 새 정보이나 전체 비교에서 중복 발견으로 취급. 95개는 qualified contracts이며 실제 게임 완전 지원 아님.
- D3 L300–338 AlphaSim https://tftalphasim.com/en 직접 열린 페이지 Set17.8 4개월 전 snapshot, 한국어 링크/시뮬레이션 기능 확인, 최신 검색 결과 Set19/19.2 표기 확인. 최신 UI 및 200회 옵션 직접 확인 불가. D3의 제품 후보 발견만 확실히 인정.
- D3 L343–382 Thief's Gloves 슬롯 점유와 잠정 35종. 예시 C(37,3)=7770 산술 일치; 실제 19.2 전체 목록/슬롯/전략가 계열 분류는 미검증. 사용자가 요구한 합법성에 슬롯 비용을 추가하는 가치 인정.
- 양군 CommunityDragon https://explore.communitydragon.org/tft/ 및 /latest/ 직접 접근 실패. 최신 검색 결과 latest 18.7.0, pbe 19.1.0 및 19.1.0 디렉터리 지지. stale 최신 경로에 대한 발견 가치는 인정, 전체 현행 경로/파일 크기 미검증. TFT Set Database https://tftset.com/about 직접 실패, 검색 원문에 @MagicDamage@ template 존재 확인, ? 처리 상세 미확인. 외부 실행/설치 없음.

## H14 연속 연구 진단
1. 양군 모두 첫 회차의 미해결 문제에서 실질적인 새로운 근거 확보. B는 엔진 내부의 코드 8개/지표 및 유지관리 제한에 집중, D3는 데이터 수집 구현·타이밍 후보·특성/아이템 예외에 집중. 서로 다른 연구 경로가 상호보완적.
2. 접근 복구: B가 일반 branch/API 실패 후 raw 직접 경로로 전환한 성공 사례. D3는 tftkit raw 설정 확보와 CDragon 상위/버전 경로 확인. 기존 엔진 디렉터리 실패 자체는 D3가 복구하지 못함.
3. 양군 19.2 상세 원본 미확보, 실제 게임 행동 검증 및 권리 미확정 상태 유지. 결정은 좁혀졌으나 완성/실제 절감 입증 아님. D3의 첫 회차 Unreal 오류 명시 정정 없음.
4. 후속 연구에 관한 사용자 가설은 양군의 실제 진전으로 지지되는 사례. 다만 처음 D3가 의도적으로 분할했는지, 일반 채팅 컨텍스트/출력 한도 때문인지 입증되지 않음. 검색·조회 예산 증가와 명시적인 공통 후속 프롬프트가 혼입됨. UDRP 고유 우월성 미입증.
5. 같은 입력으로 B/D3가 서로 다른 유용한 연구 방향을 개척. 두 보고서의 결합 가치는 높으나 두 군 결합은 단일 군보다 더 큰 예산이며 UDRP 실적이 아님. 동일 총예산 2×2 통제 필요.
6. 현재 두 회차 종료, 15 제출 답변(13 최초+2 후속), 5 과제. Alpha.1~4 동결. 다음은 준비된 P1-D4를 새 프로젝트 외 임시 채팅에서 1회 실행하고 같은 P1-CONTINUE를 같은 채팅에 1회 전달하여 회차별/누적 B/D3/D4 비교. 기존 기준 유지, 동일 조건 확인 가능한 범위 기록. D4까지 공개 회귀 진단, 이후 새로운 과제로 일반화/독립 holdout 필요. 무한한 회차 확장은 보류. 출시 게이트 NOT_RUN. 제출 원문 공개 금지.
