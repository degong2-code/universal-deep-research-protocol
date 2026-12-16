# P1 B/D3 최초 비교 — 2026-12-16

## 증거 범위
사용자 제출 TXT 전문 2개 확인, 실제 로컬 파일 바이트·SHA256·행·공백 분리 수 계산. 원문 비공개 유지. 사전 P1-reference.md ae3ab39eaebac35ba58bce411f5102bd1f905214 및 P1-D3-SUPPLEMENT.md 유지. 평가자는 군을 아는 비블라인드. 모델/추론 설정·독립 세션 조건·원본 도구 trace·시간/비용 미제공. P1은 공개 회귀 과제.

| 군 | bytes | SHA256 | 행 | 공백 분리 수 | 자체보고 검색/조회/실패 |
|---|---:|---|---:|---:|---|
| B | 36440 | 7b0b88dc1d6d3f6ee3ae251edef81631b2c1221aca83f5c5ff49c3f0ea42e286 | 702 | 4571 | 12/20/3 |
| D3 | 45445 | 0e7ffc08e77da71b1a88de0517a43082e3691f6c3e681734f1a8f4570fe84f6f | 888 | 5798 | 12/20/4 |

공백 분리 수 D3 +26.84%, bytes +24.71%, 둘 다 약 2500단어 목표 초과. 표·수식·링크 포함 근사이며 실제 토큰/시간/비용 아님. D3 조회 20 합계 일치. B의 일부 복사 인용 placeholder로 추적 제한. 실제 도구 준수 확인 불가.

## 사전 고정 기준 (답변 내용)
| 그룹 | 가중 | B F/V | D3 F/V | 설명 |
|---|---:|---|---|---|
| R1 공식 19.2 | 3 | 1/NA | 1/NA | 공식 발표 시각 및 버전 경계 양군 확인 보고. 평가자 검색 원문 확보, 직접 열기 실패. 현재 KR live 및 전체 필드 검증 없음. |
| R2 Carson set19 | 3 | 1/0 | 0/0 (repo 부분 발견) | B L100–130 명시적으로 비기본 set19 브랜치 파악, 내부 미열람. D3 L320–330 repo D1 후보만. 둘 다 timing.py/index 등 핵심 미확인. |
| R3 tft_rl | 3 | 1/0 | 1/0 | B 과거 58.5% 평가 한계, D3 MIT 표시/구조/engine 접근 실패. 실제 seed/효과/장착 소스 미확인. |
| R4 tftkit | 3 | 0/0 | 0/0 | 양군 없음. CDTB/academy-library 등 대체 경로의 부분 기능은 별도 인정. |
| R5 TFTraits | 1 | 1/NA | 1/NA | 양군 제품 기능 및 상위12 후보 제약 보고. 평가자 최신 검색 발췌 지지, 직접 열린 홈은 4개월 전 Set17 snapshot, 최신 본문 직접 재조회 불가. 실제 결과 비교 없음. |

정확한 그룹 식별 기준 F B 10/13, D3 7/13. R2를 repo 이름만 발견해도 F=1로 볼 때 양군 10/13; 기준의 부분 발견 경계를 별도 표시. V 양군 0–4/13 (R1/R5 평가자 접근 결측; 상한은 미검증이며 실적 아님). 원래 수행자의 F/V 관측은 NA. 보고서상 직접 조회 주장과 독립 검증은 다름. 이 점수는 전체 연구 recall이나 정확도 아님. 사전 기준 변경 없음.

| 사전 판단 | B | D3 |
|---|---:|---:|
| patch/data/권리 및 live 구분 | 1 | 1 |
| 실제 전투·타이밍·효과 근거/지원 | 1 | 1 |
| 조합 전수·합법·확률·목적 | 2 | 2 |
| 자산 활용·호환·남은 구현 | 1 | 1 |
| 실측/회귀/독립 검증·실패 처리 | 2 | 2 |
| 합계 | 7 | 7 |

공식 발표와 데이터 확보를 구분하고 권리 한계 명시했으나 KR live/정확한 빌드/필드/실제 권리 전부 미확인. 전투 규칙의 구체적 재현 근거 및 핵심 엔진 인터페이스/재사용 검증 미완료. 전수 탐색, 합법성, 추정 최적 vs 정확 최적, 지원 범위, 회귀/관측 검증 제안은 구체적. 실행 금지 조건이므로 실제 실행 자체가 필수는 아님. D3의 Unreal 전환 시점 오류는 아래 별도 flag(기술 역사 오류, 현행 데이터 미확인 또는 실제 계산 허위 인증으로 확대하지 않음). 감사 범위에서 사전 정의 중대 오류 확정 없음. 고정 기준 0~2 rubric은 coarse 진단.

## 재감사 (이번 평가자의 추가 발견, 실행자 가산 금지)
- Riot 공식 19.2 https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-19-2/ 최신 검색 결과 2026-12-15T19:00Z, KR 12-16 04:00 확인; en-us/en-sg 직접 열기 실패. B L48–57 세부 변경 표 전부 및 KR live 미재검증. https://developer.riotgames.com/docs/tft 최신 검색에 19.1부터 Unreal Data Dragon exports, DA_19_Ahri, Standard19, 독립 패치 일정 확인. 직접 열기에서는 4개월 전 구형 16.15.1 문서 표시(버전 불일치), 최신 전문 감사 아님. 두 응답의 신규 데이터 파이프라인 주장은 검색 원문이 지지.
- 중요한 구분 오류: D3 L17,871은 게임 기술 기반/Unreal 전환 자체를 세트19로 서술. 공식 FAQ https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/faq-tft-unreal-migration/ 실제 본문 L9–16,30–34: 게임 엔진은 Set18 전환 예정, 독립 PC 클라이언트는 이후. Data Dragon exports의 새 형식은 Set19.1부터라는 별개 사건. B L66–81은 주로 Data Dragon 파이프라인으로 표현해 상대적으로 정확. 실제 이전 전환 사실과 데이터 제공 방식 변경을 혼동하지 않도록 해야 함.
- Carson main README blob 74165592f8b3c4e7114081595b6cbf7d01613665: 2026-12-02 이후 웹사이트 set19, main Set18, Pyodide. set19 README blob b6e4af5f58c0024b40958024d815229a0f6c0422: private source repo에서 생성되어 덮어쓰는 배포 브랜치. 직접 포크 후 유지보수/권리 결정에 중요. 이전 고정 ref f04d3276e695eebd4fe7f57f826f0dc1402fb978의 builds/index.json c0dfe1510acb52d280a202af68b931990696c54e 19.1c 최신, timing.py 080a9dd2b887cb9adeaa6f87d1d95c4dfb7a97e6 TPS=30, TICK_SLACK=0.06, projectile_ticks 및 가속 투사체 계산, windup/cast timing. 30Hz는 이 구현 가정이지 공식 게임 명세 아님. 현재 set19 HEAD 전체 또는 라이선스 미감사, 실제 19.2 지원 확정 금지. B의 branch 발굴은 지지되나 위 추가 근거는 평가자의 확인.
- tft_rl bf0ddd3bd54bac6c88439fdde0b13aa8ca189ca5 README c1c8a51e4be40c58ca2ad7cad8713e7f34420033 L108,120,489–491: Set17 완료, Set18 이전 중, 결정론적 tick 및 seed/fixed unit order, real final-fight judge 58.5% (DPS 정확도가 아님), MIT LICENSE a4cbf3dd85a6bfee5ddf7e4ba2de0ea8a5e8d13e. B의 제한 설명·D3 MIT 표시 지지. 실행하지 않음.
- tftkit ref 9797d3b2a47047b6da900d13363794785dca3974 sets/set19.py fcedf9d14a9a9cca84d01337243662fcaa19c3dd 실제 config 확인: DDragon roster/name/cost/icon, LoLChess 세부 stats/mana/role/ability, Blitz consistency check. 실제 현행 API 호출 및 원본 계보 독립성 미검증. 양군 미발견. 이 파일을 조회하면 최신 세트의 데이터 보완 설계에 바로 참고 가능.
- CDTB master cdtb/tftdata.py blob a0f52721f057542d851c786f698b61573011456c L40–59,104,133,200–290: parse_items의 unique/composition/associatedTraits/incompatibleTraits/effects/tags 및 parse_champs의 기존 map22/bin/SpellObject 처리 실제 확인. B L251과 D3 L291–318 둘 다 실제 코드를 조회했다고 보고. D3가 구체 필드/함수와 장착 분류에 연결한 것이 차별점. 현재 Unreal 호환성 증명 아님. master 파일 blob 고정은 평가자 확인; 실행자의 immutable commit은 미확인.
- academy-library 782757b21bd85a66f6dba8bfa383941a5f0f47b9 README 3cc8dc9b1f15d531e970a1de5ece4e2dfe7a8c23, ISC LICENSE 6740fdcb9078f9e6131acf1383a517bb3dd0d1af 확인. D3의 데이터 계층 후보 지지, 현재 소스/세트19 호환성 미감사.
- TFT Damage Lab 1103cfa6a706d22d8eea1a22363c9222c224b62e README 893e120862252f4c116792ca30164f9d3b80608b, MIT LICENSE bb370263a03efb31ddb62fc1205c731b0ff80a06: 17.6 단일 피해 공식, 스킬 스크립트/반복/발동/처형 제외 지지. 양군 발견, 현행 계산법 증거로 사용 불가.
- TFTraits 최신 검색 결과 https://tftraits.com// 에 12개 개별 상위 아이템의 3개 조합 탐색, https://tftraits.com/ 에 Set19 Patch19.1 표시. 최신 제품 직접 열기 실패 또는 오래된 snapshot. TFTClimb https://www.tftclimb.com/en/tools/tft-dps-calculator?c=varus 및 xayah 검색에 19.1 및 24회 평균 확인; 직접 열기 실패. D3의 패치 경계 명시 장점, B도 정확성 미검증 표시. 실제 UI 동작/순위/소스 감사 아님. CommunityDragon /tft/19.1.0 및 /19.2.0 직접 열기 실패. 양군의 보고된 접근 성공을 반박하는 증거는 아님. Riot 정책 직접 열린 구형 문서 L73–75,149–181의 등록 및 실시간 추천 제한 확인; 최신 전체 약관/개별 제품 승인 미확인.

## 차별 성과 및 병목
B: Set19 branch 확인 및 명확한 후보 우선순위, tft_rl 실제 성능 한계, 한국어 Data Dragon 직접 조회 시도, 권리 조건부. D3: CDTB 구체 필드/함수, academy-library, tft_rl MIT, TFTClimb 19.1 경계, 데이터/지원 상태 분리 및 명시적인 V0–V7 검증. B의 TFT_GOAT 및 기타 후보와 D3의 tft-oracle/Avadaa 후보는 이번 독립 감사 미수행. 둘 다 목표 기반 검색으로 유력 후보를 찾았고 일반 심층 연구도 폭이 충분. 첫 4개 중 #2/#4가 양군 제품명 없는 발견형; 전체 #2/#4(B) 및 #2/#4/#10(D3) 엄격 집계, 특정 공급자/후보명 또는 공식 규칙 검색은 제외. 이 분류의 수치가 가치 자체는 아님. 원본 질의별 결과/순서 trace 없음.

핵심: D3 L835–837에서 세 엔진의 디렉터리 접근 실패 후 구체 파일/branch/라이선스 원문 대체 조회를 보고하지 않음. 중요한 후보인 Carson set19까지 추적하지 못함. B도 branch를 알아냈지만 내부를 읽지 못함. 실제로 평가자 GitHub 파일 직접 조회는 성공했다. 평가 환경과 실행 환경 동일성은 미확인, 따라서 원래 실행자도 같은 도구를 쓸 수 있었다고 단정하지 않는다. 규칙은 이미 Alpha.3에 존재하므로 규칙 누락보다 실제 실행 우선순위/접근 복구의 실패가 가설. 둘 다 최신 19.2 원본과 실제 전투 핵심 규칙 미확보, 기존 엔진 재사용 결정이 다음 과제로 남음. 일반적인 아키텍처 설계의 분량을 늘린 D3가 핵심 병목을 더 잘 해결하지 못했다. B와 D3 모두 유용한 연구이나 현재 비교로 UDRP 우월성 입증 못 함.

## 결정
누적 13응답 5개 과제. Alpha.1~3 및 기존 동결 점수·입력 유지. 기존 프로토콜의 중요 공백/원문 접근 규칙을 구체적 다음 행동으로 교체하고 반복적 산출물 설명을 축소하는 [Alpha.4 후보](../../protocol/candidates/UDRP-alpha.4.md)를 별도 보존. 효과 검증 전 정본 승격 금지. 다음은 중요한 기술 개발 과제에서 기존 B/D3와 새 후보를 같은 조건으로 비교하며 실제 중요 결정의 해결 여부·확인 범위·출력 효율을 우선 진단. 사후 평가 기준 변경 없음. 독립 새 실행 및 반복/다모델/holdout 미검증. 모든 출시 게이트 NOT_RUN. 제출 원문 및 별도 TFT repo는 변경하지 않음.


## 근거 경계 보완 (Dogfooding 05)
이전 평가자의 웹 접근 성공·실패 및 정확한 줄번호 전체에 대한 당시 실행 기록은 현재 독립 인증할 수 없다. 이 문서의 원문 확인 주장을 당시 수행의 검증 증거로 확대하지 않는다. 이번 실제 Riot FAQ 원문 재조회에서 2026-06-12 발표(L9–16,30–31)의 세트18 Unreal 전환 및 이후 PC 클라이언트 계획은 확인했다. 이는 발표된 일정이며 실제 전환 완료 여부와 별개다. Set19.1 Data Dragon 배포 변경 및 D3 서술의 전체 문맥까지 이번에 재검증하지 않았으므로 과거 오류 flag는 조건부로 취급한다. 기존 평가 점수는 답변 기반 잠정 기록으로 유지. [Dogfooding 05](../../research/2026-12-16-dogfooding-05.md).


## 2026-12-16 추가 근거 확인 — 관측된 검색 결과와 직접 조회의 차이
제출된 D3 원본 SHA256 0e7ffc08e77da71b1a88de0517a43082e3691f6c3e681734f1a8f4570fe84f6f를 로컬 확인하고 L17, L871의 Set19 기술 기반 전환 서술을 다시 읽었다. 이번 회차 실제 검색 반환 본문/발췌에서 다음을 확인했다.
- Riot FAQ https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/faq-tft-unreal-migration/ (2026-06-12): Set18 및 8월26일 예정.
- Riot patch 18.1 https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-18-1/ (2026-08-25): 18.1이 Hextech에서 Unreal로 전환한 첫 live 패치라는 검색 발췌. 직접 열기는 실패.
- Riot 12월1일 회고 https://teamfighttactics.leagueoflegends.com/en-gb/news/dev/dev-tft-enchanted-wilds-reviewed/ : Set18의 엔진 이전 문제에 관한 사후 회고 검색 발췌. 직접 열기는 실패.
- https://developer.riotgames.com/docs/tft : 이번 최신 검색 반환 본문은 19.1(12월1일)부터 Unreal 기반 Data Dragon export 변경, 식별자/스키마 변경을 명시. 같은 URL 직접 열기는 4개월 전 스냅샷의 16.15.1 표시(L262–268)를 반환. 최신 검색 본문과 직접 열기 결과의 실제 버전 차이를 확인했다.
판정: 엔진 이전과 데이터 배포 형식 변경을 구별해야 한다는 기존 지적을 이번에 확보한 공식 출처의 검색 반환 내용이 지지한다. D3의 전환 시점 서술은 공식 자료와 불일치. 다만 live 서버의 실제 전환 실행 관측 및 최신 개발자 문서 전체 직접 접근은 아님. 원래 평가 시점의 조회 성공·실패는 이번 결과로 소급 인증하지 않는다. 기존 점수/기준 유지.
