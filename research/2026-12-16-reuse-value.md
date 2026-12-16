# 재사용의 실제 가치와 측정 — 2026-12-16

EVAL-01/RES-01. Alpha.1 변경 없음. 이번 목적은 발견 자산의 수가 아니라 사용자 프로젝트의 개선을 평가하는 방법을 구체화하는 것.

## 기존 연구 근거
- Chen, Usman & Badampudi (2024), https://doi.org/10.1016/j.infsof.2024.107451 : 30개 산업 사례 연구의 SLR. 품질/생산성 개선이 주요 평가 대상이고 비용도 별도로 조사. 원문 PDF https://bth.diva-portal.org/smash/get/diva2%3A1849043/FULLTEXT01.pdf 의 텍스트 일부(§6 및 표 7/9 포함) 확인. PDF 화면 확인 시도는 접근 오류, 출판사 직접 열기도 실패. 검색에 노출된 초록 및 PDF 텍스트 근거에 한정. 연구마다 공수·결함·비용 등의 정의가 다르며 재사용 효과의 크기를 UDRP에 이식하지 않는다. 보조 자료 https://zenodo.org/records/10649264 메타데이터 확인, 첨부 PDF 미감사.
- https://www.sciencedirect.com/science/article/pii/S0950584918301083 (2018 연구 검색 결과): 산업으로 이전된 재사용 효과의 실증 자료 부족 지적. 전문 미확인.
- https://www.sciencedirect.com/science/article/abs/pii/S095058490700081X : 재사용 경제 모델에서 재사용 없는 경우와 재사용하는 경우 비용 차이 관점. 검색 초록 확인, 전문 미확인.
- Becker et al., https://arxiv.org/abs/2507.09089 및 https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ 검색 결과/초록. 2025년 초의 특정 숙련 개발자 RCT(16명/246 과제)에서 AI 허용 시 수행 시간이 19% 증가했다고 보고한 사례. 주관적 예상과 실측의 차이가 중요. 현재 AI나 바이브코딩의 일반 성능으로 해석하지 않음. 최신 후속 실험의 결과 미확인, 논문 전문 미감사.

## UDRP에 필요한 평가: 단순 발견 → 검증 → 적용
기존 [EVALUATION_PLAN](../benchmarks/EVALUATION_PLAN.md)의 Avoided Work, Reuse Readiness, Decision Improvement를 [REUSE_VALUE_RUBRIC](../benchmarks/REUSE_VALUE_RUBRIC.md)으로 구체화. 비용에는 탐색·적합성 확인·이해·도입·수정·통합·검증·운영을 포함. 가중 기능 커버리지와 작업 절감은 서로 다른 값. 여러 자산의 중복 기능을 합산하지 않고 요구사항별 수락 조건을 고정한다. 같은 결과물을 다른 방법으로 만들었을 때의 시간·실패·품질을 측정하기 전에는 실제 개발 절감이라고 하지 않는다.

H12: 요구사항별 재사용 판단 및 전체 비용을 분리하면, 단순 후보 개수 중심의 연구보다 유용한 선택을 더 잘 평가할 수 있다. 아직 검증 전. UDRP 본문을 늘리기보다 기존 5단계의 효과를 측정할 평가 도구로 우선 사용.

## 연구 로그
웹 질의 10개: software reuse economics cost model integration adaptation avoided development effort software engineering reuse cost COCOMO II; software engineering component reuse measurement avoided effort integration testing empirical software reuse systematic review; systematic review indoor ventilation carbon dioxide proxy infection risk limitations classroom ventilation CO2 official guidance ASHRAE CDC WHO; classroom ventilation CO2 monitoring randomized study learning performance systematic review ventilation carbon dioxide classroom; "Understanding and evaluating software reuse costs and benefits" pdf repository author 2024; classroom ventilation Twardella concentration cluster randomized 2012 no effect concentration performance full text; classroom ventilation schoolwork Wargocki 2015 increased ventilation performance 25866236 abstract results; UK Department for Education CO2 monitors ventilation schools guidance 800 1500 gov.uk; METR early 2025 AI experienced open source developer productivity randomized controlled trial time estimates 19 percent slower study; software reuse cost benefit Chen Usman Badampudi 2024 30 primary studies quality productivity reuse costs. P5 관련 원문 및 접근 실패는 P5-reference에 기록. 외부 모델 실행 및 산업 사례 독립 재현 없음.
