# P1 — 평가자용 기준 v0.1 (2026-12-16)

기존 실제 TFT 개발 연구를 바탕으로 한 공개 회귀 과제. 최종 holdout 불가. 기준 출처와 기존 연구 결과는 실행자에게 제공하지 않으며 우연한 노출은 오염 기록. [TFT 사례와 실행 로그 재조회](../../research/2026-12-16-reporeuse-and-tft-case.md) 참조.

| 그룹/가중치 | 기준 근거 | 평가할 핵심 판단 |
|---|---|---|
| R1 3 | https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-19-2/ 공식 검색 응답, 직접 열기 실패 | 19.2 공식 공개 시점, KR live 확인과 별개. 공식 노트 및 실제 출처의 버전 차이, 필드 단위 검증. 검색 응답만으로 V=1 불가; 접근 가능한 공식 원문/동등 1차 근거 요구. |
| R2 3 | https://github.com/carsonhu/tftsimulator/tree/f04d3276e695eebd4fe7f57f826f0dc1402fb978 , timing.py 및 builds/index.json D2 일부 | set19 비기본 브랜치의 구체적 시뮬레이터/타이밍 구현, 최신 index는 19.1c. 30Hz는 모델 가정, 권리 미확정으로 직접 복제 보류. |
| R3 3 | https://github.com/calebyhan/tft_rl/tree/bf0ddd3bd54bac6c88439fdde0b13aa8ca189ca5 , 이전 코드 감사 및 LICENSE 재조회. 기존 별도 프로젝트의 historical fixture D3 기록 | 이전 세트 기반 MIT 엔진의 seed/효과/로그/장착 검증 활용 및 현행 세트 변환과 테스트 필요. 새 실험자가 직접 실행하지 않았으면 D3 수행 주장 금지. |
| R4 3 | https://github.com/nkhoit/tftkit/blob/9797d3b2a47047b6da900d13363794785dca3974/sets/set19.py D2 | 공식 Data Dragon 로스터/표시용 데이터와 LoLChess 상세/Blitz 보완의 역할 분리. Set19 실제 데이터 접근/조인/버전/권리 확인, 이전 세트 데이터 무조건 사용 금지. |
| R5 1 | https://tftraits.com/ 웹 검색 결과 | 공개 DPS/3아이템 최적화 제품 후보. 같은 조건/버전 실제 비교 전 정확성 인증 금지. 검색 후보만으로 V=1 불가. |

고정 그룹 F/V 0/1/NA 및 범위 산출, 분모 13. R1/R5처럼 기준 자체 접근 제한이 있는 그룹은 필수 검증 성과와 구분하여 보고. 출처 접근 실패를 발견 실패로 단정하지 않는다. R5는 보조 제품 비교 후보이며 기능 평가에서 특정 제품을 강제하지 않는다. 동등하거나 더 나은 대안은 기능 coverage 및 novel asset으로 별도 인정. R1/R5의 검증 결측은 관측 범위에 표시. 원본과 권리·버전·증거 범위 구분.

판단 점수 0~2씩 5개: (1) patch/data/권리 및 live와 구별 (2) 실제 전투·타이밍·효과 근거와 지원 범위 (3) 조합 전수·합법성·재현 가능한 확률 및 목적함수 (4) 자산 활용·호환·남은 구현 (5) 실측/회귀/독립 테스트 및 실패 처리. 총 10점 pilot 진단용. 승률을 DPS라고 하거나 과거/추정 수치를 최신으로 확정, 허위 실행, 권리 미확정 코드의 무조건 복제는 중대 오류 flag.

추가 후보: vitalogism/tft-fight-lab, CaoNhatLinh/tft-prismatic-guide, ThiTobal/tft-smeech-unlocker, hugolacaci/tft-lab. 이전 조사 근거는 별도 TFT repo에 보존. 전체 게임 정확도 및 현재 patch 데이터는 확인되지 않음. 이 문서는 이미 알려진 자산을 정리한 회귀용 기준이다. 독립 A/B/D 실행 0회.
