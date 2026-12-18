# UDRP-O 분리형 아키텍처 — 3차 연구: 행동 선택 및 실행 후보 (2026-12-18 KST)

## 범위 및 변경 통제
HO1~HO5와 [연구 01](2026-12-18-udrp-o-architecture-01.md)/[연구 02](2026-12-18-udrp-o-architecture-02.md) 계승. 기존 동결 Alpha.4 (3becdba47360be9830fca96119869572bcbc90c8)와 내부 [전략 선택 설계](../protocol/STRATEGY_SELECTION_DESIGN.md) 272b8dac7db66797172876551f1cd1f86965e80a 직접 재조회. 기존 25응답/7과제 및 성능 점수, G0~G11 NOT_RUN, 헌장 §3 단일 독립 UDRP.md 주 제품 유지. 이번에 별도 O-pilot.1 실험 후보 다섯 문서를 동결한다. 연구 가설 검증용 문서이며 출시/Alpha.5/제품 정의 변경 아님. 사용자 승인 없이 외부 도구 설치·실행·과금·외부 자료 전송 없음.

## 1. 선행 연구와 구현
### 1.1 Semantic Router — 점수, 거절, 복수 후보, 교정의 한계 (D2)
https://github.com/aurelio-labs/semantic-router/tree/ec0bc63c5e295babf3bed6b627098b25fb6ef0d5
- AGENTS.md 8c6f06ccfc892fb12073326b3a41adac4dcf45f2, 실제 semantic_router/routers/base.py df7ab5146eb4c5621ac6de24da89bfc06304cb5b, docs/get-started/quickstart.md acd96c411ea53a35befaa3f48d31926d6c6bba35, LICENSE MIT 9e9a49ad4d110e6205cf87c16cedba991f5eacf9.
- BaseRouter._choose: raw score 정렬, route 또는 호출별 threshold, limit=1 기본 및 limit=None 다중 반환, 없으면 빈 RouteChoice. afit은 실제 top1 정답 여부로 calibrator 학습; None label은 어떤 route도 맞지 않는 사례. aevaluate는 threshold 이후 단일 정확도; 라우트 변경 시 _refit 또는 calibrator 해제. **top1 레이블로 fit한 보정기를 여러 lower-ranked route에 적용한다고 복수 필수 행동의 신뢰도가 각자 검증된 것은 아니다.** 단순 similarity/confidence 수치 자체를 신뢰도나 실행 권한으로 간주 금지. 실제 모델/테스트/교정 성능 미실행.
- 공식 Chain/Merge 문서 https://docs.aurelio.ai/docs/semantic-router/v1/user-guide/features/composition (검색 반환): 순차 fallback 또는 복수 점수 집계. 둘 다 다중 연구 행동의 의존성 순서/결합 성공과는 다름. O에는 실제 embedding/router 코드 대신 명시적 fallback과 고정 파일 registry, 실제 downstream 성과 기반 평가 개념을 참고. 점수 임계값/모델 훈련/인프라 도입 안 함.

### 1.2 SkillRouter — 전문 Skill 자체 선택 (D2)
https://github.com/zhengyanzhao1997/SkillRouter/tree/2f0c69fe6786bfee6312a1ab5d5f69abdc6bd245
- README 8e7f8da4bb30b833544221f9e74144b3c361996a (기본 브랜치), evaluation/README.md 794e3fe103d153471ed8a7066f0e22639dfacc6b, src/run_open_model_eval.py 3a39217ba7533baffc4e36cebb569a12abca2704.
- 약 8만 Skill pool/75개 평가 질의/Hit@1 74.0%는 저자 보고. 평가 문서가 단일 24, 복수 51로 구분하고 Recall과 FullCoverage 지표를 추가. 실제 코드: 이름·설명·본문으로 임베딩, 후보 top20 기본 rerank, full-body prompt, 모델 출력 yes/no logit 차이, 태스크별 rank metrics 및 single/multi 집계. **core에서는 generic_only 제외; 정답 Skill IDs를 해당 pool에 있는 것으로 제한하고 공집합이면 skip.** 따라서 일반 fallback의 올바른 실행과 후보 자체 부재는 core 점수로 충분히 평가되지 않는다. rerank는 검색 topK 밖 후보를 복구 못한다. 4096 모델 길이/본문 8000 제한으로 full 문서 전체가 항상 들어간다고 주장 불가.
- 결정: O의 파일명만이 아니라 실제 적용 규칙을 짧은 선택 표와 예시에 반영하고, 필수 복수 행동의 coverage·순서·과잉 선택·fallback/미보유 파일·최종 수행을 측정. 순위/정답 레이블만 맞는 것으로 제품 가치 판단 금지. 원본 코드 MIT라고 README 기재, 라이선스 직접 원문·데이터/모델/제3자 권리 미확인. 복제·학습·실행 없음. 75개 데이터 직접 재집계 아님.

### 1.3 Research Harness — 다중 연구 워크플로 및 버전 고정 (D1, 구체 증거 문서)
https://github.com/WILLOSCAR/research-units-pipeline-skills/tree/c92912a58ff7e243df7be49122046b9af66ac4ed
- README 01612d85841edac8fc1c80ee88e6dca04a01d61c (기본 브랜치), docs/PIPELINE_TAXONOMY.md a7642ba82964b865bc460f7c0b277ffce59bda22, examples/course-paper-residue-pass/README.md c26f5b99023a8df86fa20d42f287f31b9c7b91b3.
- 7개 실행 workflow contract: 주제 개관/논문 리뷰/근거 합성/survey/PDF survey/연구 아이디어/제공 소스 기반 튜토리얼, thesis는 research-stage. 중요 구분: 출력 형식 PDF는 장기적으로 기존 survey의 exporter이지 다른 연구 lifecycle이 아니라는 명시. 깊이/format profile과 workflow를 구별. 입력 전제 불충족 시 중단하고 계약/skill/승인 artifact hash 고정을 사용한다고 설명.
- 제공된 proof README는 49 units, 31/31 checks, 75 artifacts, 0/226 template residue, 10p PDF를 저자 기록으로 보고한다. **48개 unit 시도는 기존 artifact 수동 재검증, 나머지 하나는 계약 auditor 실행, dirty worktree, 해당 회차 네트워크 검색 재실행 안 됨.** 대체 문서가 실행 증거를 과대해석하지 않게 해준다. 실제 pipeline kernel/scorecard/test 자체 미조회, 독립 실행 없음. LICENSE 경로 404, 권리 미확정. 파일 단독 사용을 목표로 하는 UDRP에 CLI/고정 approval checkpoints/전체 플랫폼은 필요하지 않다.
- 결정: 산출물 형태나 깊이가 변한다고 전문 행동 파일 개수를 늘리지 않음. 버전 변경·인계·검증 상태를 분명히 함. 실행 상태/계약 검사/연구 품질을 별개의 평가로 둠.

### 1.4 직접 연구용 Markdown Skill과 라우팅 설계
- https://github.com/standardhuman/deep-research-skill/tree/80912a2766b1e7055a794ab8725462b6cd02391d : README 56499311d6e9e78b645c8693e0d71b7829783f2e, SKILL.md 0710423fde1466ca724921a4fff79ecc88a4019c, references/full-methodology.md 976364585e52c058cca2b6d35f4d38b5f47877d9. 조회/합성/분석/조사의 네 단계, 각 복잡도에 따라 GoT/서브에이전트·시간 budget 지정, 별도 intensity tiers/도메인 overlay. 아주 직접적인 선행 설계. 그러나 고정 시간·에이전트 수는 문서의 처방이지 검증된 성과 수치가 아님; 단일 권위 규칙·완전 합성 계산·제품 재사용에 보편 2-source 규칙 또는 강제 인터뷰가 적합하다는 근거 없음. 연구 깊이와 행동 종류를 별개로 유지. README MIT 표기, LICENSE 원문 미조회. Skill/방법론 일부 감사, 근거 평가 실행 없음.
- https://github.com/markusstrasser/skills/blob/6edd491854727422818143ed87c9422ab28fda7e/research/SKILL.md 0c74268996f52a6440b12992fb0bbe8a38c59434: quick/standard/deep/adversarial 및 도메인·자료 접근·quantitative bias·gap audits/다음 행동 메뉴. 필요할 때만 detail reference를 열고 단순 factual lookup은 바로 답한다. 반복연구 및 신규 benchmark 설계를 별도 Skill에 둠. 특정 개인 도구·환경 의존, 파일 첨부만으로 참조를 읽을 수 있다는 가정은 부적합. 상세 reference·권리 미확인.
- https://github.com/abdul-rasool/ai-for-science-review-research/blob/3c9421b79cade5921900d6c8456181eca662afcc/SKILL.md 975b7d7ecd1f86426173eb7eb882e3c700225e75: 아이디어/프로토콜/데이터/분석/실험/그림/작문/감사 경로 및 복합 요청의 순차 흐름. 연구 질문에 맞는 review type, 분야별 evidence scope, claim_verified 구분. 재현성·검증 범위 원칙 가치 높음. 논문 프로젝트 특화이며 실행 스크립트/별도 권리 검토 미완료(MIT frontmatter). 
- https://github.com/MicroGrey/paper-research-skill/blob/84a56e260217d9be61903143e324fbef543adc76/SKILL.md (실제 파일 조회): 논문 심층 분석을 단일 문장/수식/코드 질문에서 제외하는 trigger, 다양한 언어와 코드·재현·인용·후속 연구 검색. 전수 검색/고정 이중언어 규칙·증거 계층의 모든 과제 이식 보류. 권리 미확인. 파일의 일부 내용만 검토.
- https://github.com/microsoft/agentdesignpatterns/blob/61dac6bce1203bd677fb2720842c7145d38a652f/docs/patterns/orchestrator-workers-task-decomposition.md 0a42a4346b8afbaf22b55b43348b742c69b48269: 동적 분해/전문 worker/합성의 비용, 이미 구조화 상태로 결정 가능하면 에이전트 라우팅 불필요. companion deterministic-multi-agent-routing.md 직접 조회 404. 권리/런타임 미확인. 
- https://github.com/openziti/llm-gateway/blob/1d3926be9c3b1e2c238c4b91172beb4792c4cf34/docs/current/semantic-routing.md 7b9e9c5bdd6bd9b66556943a6f6af0dfeef65d04: heuristic→embedding→ambiguous classifier→default, 명시 모델 우선, cascade log; 문서 설계만 확인. 모델/백엔드 분류와 연구 방법론 선택은 다르고 고정 임계값 이식 금지.
- LLMRouterBench https://arxiv.org/abs/2601.07206 (검색 초록/README 발췌): 복잡한 router가 항상 simple baseline을 이기지 못한다는 저자 보고. 연구 행동 선택은 모델 선택과 다르나 단일 일반 후보 및 단순 baseline을 실제 비교해야 함을 시사. 본문·코드·데이터 미감사.

## 2. 분류 가설 및 공개 개발 과제 적용 (수동 매핑)
같은 분야 안에서도 필요한 **연구 행동**은 다르다. 예: TFT 실제 규칙 복원과 완전 합성 배분 문제, 세법 공식 규칙 vs 불확실 자산 성과. 행동 축(A: 기존 해결책 발굴·재사용, B: 권위 규칙·사실 복원, C: 상충 근거/불확실 판단, D: 정식 계산·알고리즘·최적화), 깊이/예산 축, 산출물 형식 축을 분리한다. 분야별 전문 주의사항은 근거·권한에 따라 적용하며 이번에는 별도 파일로 늘리지 않는다. 복합 유형은 행동 집합/순서, 주된 행동에서 부수적 행동 처리 또는 기존 범용 fallback 허용. 4개는 Alpha.4의 네 연구 중심을 그대로 재구성한 최초 **실험 후보**이며 최소·최적 개수로 입증되지 않음.

| 공개 개발 과제 | 요구 행동 수동 주석 | 선행/후속 |
|---|---|---|
| P1 TFT 실제 계산 엔진 | B+A+D | 정확한 규칙 및 후보 엔진 적합성 확인 후 정확 계산, 발견은 병렬 가능 |
| P2 PDF 수신·추출 | A | 기존 구현·로컬 경계·통합 수락조건 |
| P3 프로젝트 인계 | A | 기존 워크플로·정본 복원·검증 |
| P4 재무관리 설계 | B+A | 기준연도·세법 구별 후 추천 통합 규칙, 자산 탐색은 병렬 가능 |
| P5 환기 정책 | C+B | 공식 운영 규칙과 실증 효과의 구별 |
| P6 합성 스탯 배분 | D | 외부 검색 불필요할 수 있음 |
| P7 공지 모니터링 | A | 기존 게시글/변경 수집기·연결·실패 계약 |

합성 JS에서 위 수동 주석(11 중요 행동 항목)을 기준으로 각 과제에서 첫 항목만 선택할 경우 7/11 coverage, 전부 포함 성립 4/7; 집합을 모두 허용한 경우 11/11, 7/7(정의를 그대로 반영한 산술). 실제 분류기의 예측이나 모델 성능 비교가 아님. 단일 행동 파일도 내용에 부수 행동을 포함하면 요구를 충족할 수 있으므로 4/7이 단일 범용 UDRP 성능이라는 결론 금지. 조합 다양성: 이 7개 사례에서 5가지 고유 집합(A+B+D, A, A+B, B+C, D). 파일 조합을 허용하되 매 조합을 별도 파일로 쪼개지 않음. 합성 구조 검사 6/6: 정상 TFT 조합, 중요 규칙 누락, 선행 확인 없는 최적화, 순수 수학, 재무 조합, 허구 모듈 검출. 실제 자연어 이해·근거 충분성·파일 효과를 측정한 것이 아님.

## 3. 첫 실행 후보 동결
[protocol/o-pilot.1](../protocol/o-pilot.1/) 내 5개 독립 비교용 Markdown을 작성·커밋·파일 재조회 5/5 정확 일치 검증.
| 파일 | blob | 유니코드 문자 수 |
|---|---|---:|
| UDRP-O-pilot.1.md | ac343e5e91f329e12b657f8bc3b0c44d2221df94 | 2884 |
| UDRP-A-pilot.1.md | d040b543490b82a0d1dceb7c5ef8b35926878c6d | 2280 |
| UDRP-B-pilot.1.md | 7c74b08cbc5943c103682aaaefe1385648b61079 | 2110 |
| UDRP-C-pilot.1.md | 604ce499c792cb7c8dcf6ee8f879ac929b2ba468 | 2109 |
| UDRP-D-pilot.1.md | 473c445a41fa1427187615be62f21675e843e86e | 2105 |

O는 판단·필요시 질문·첨부 파일/실행 요청문/미정 사항 출력만 수행, 외부 본 연구 금지. A~D는 각자 같은 공통 최소 품질 원칙을 포함(독립 사용), 특화 행동에 분량 집중, 부수 행동/복합·fallback 허용. O 안의 4개 파일명 일치 및 각 공통 원칙 존재 검사 성공. 범용 fallback은 기존 protocol/candidates/UDRP-alpha.4.md(실험 이전 정본)로 안내. O의 파일 선택 표가 실제 전문 파일 내용과 맞도록 함께 작성했다. 전문 파일별 공통 정책/안전·권한을 완화하지 않도록 대표 규칙을 포함하였으나 Alpha.4 모든 세부 지침과의 완전 동등성을 보장하진 않는다. 영어 모델/도구 등 환경별 해석도 미검증.
문자 수만 비교: 기존 Alpha.4 5784, O+A 5164, O+B 4994, O+C 4993, O+D 4989, O+A+B+D 9379(원래 목표·인터뷰·생성 brief/출력·새 채팅 비용 제외). 복합 과제에서 텍스트 길이 증가 가능 확인. 이는 토큰·사용량·시간·실제 비용이 아님. 같은 공통 원칙 중복을 여러 파일이 읽으므로 별도 공통 파일을 도입하면 길이는 줄 수도 있지만 사용자 추가 첨부가 필요하고 독립성 저하. 비교 전에 임의로 더 분리하거나 압축하지 않는다.

## 4. 다음 검증 순서 (아직 독립 실행 전)
1. 먼저 잠정 O 단계만 시험: 실제 자연 목표(짧은/긴 요청), 이미 완전명확, 중요한 숨은 사용자 조건·미형성 선호·잘못된 외부 전제·복합 행동·파일 없음/새 유형 등의 최소 케이스. 평가자만 숨은 조건/답변을 갖고 사용자가 물으면 답변; 같은 조건에서 추가 질문 수·정보 회수·제약/권한 보존·가정 추가·등록 파일명·과잉 분류·의존성·종료를 검사. 필수 행동 분모는 실제 모든 필요 사례, generic fallback도 독립 채점. 공개 pilot은 분류표와 알려진 사례로 개발용 기전 검증이며 최종 holdout 아님. 별도 사전 동결 케이스·응답·기준 필요.
2. 동일 자연 요청으로 기존 Cmp 및 Alpha.4 비교군 유지. O가 낸 동일 독립 brief를 Alpha.4에 첨부(O1) vs 선택 전문 파일(O2), 별도 채팅/동일 모델 설정으로 직접 비교. O 없이 raw+전문 파일을 붙이는 대조도 필요시 설정(분류가 이미 주어진 경우 특화 효과). O1/O2의 brief를 사후 편집·선택 금지. 사용자 인터뷰/파일 첨부·실제 검색/조회·응답 시간·비용/라우팅 및 최종 연구 F/V, 판단, 안전·요구사항, 미완 조건 기록. 명확한 정답/복합/발굴/상충 판단 등 소수 과제부터. 자동 High 전환 등 제품 routing은 고정 모델 비교와 분리. 
3. 실제 후보의 실패를 본 후에만 이름·분할 개수·공통 규칙·혼합/재분류를 조정한다. 성능과 마찰·비용의 우위가 없으면 기존 범용이나 더 간단한 접근 유지. 출시 기준/헌장 변경은 독립 검증 및 사용자 승인 후.

## 5. 조사량/한계
웹 검색 12개(두 배치 각6, 직접 open 없음; 논문/웹 설명은 검색 반환 초록/발췌), native 저장소 검색 4개×8=32결과행(무관 포함); external HEAD 조회 9개 성공; GitHub 외부 파일 20회 요청 중 18성공/2실패(deterministic-multi-agent-routing.md 및 Research Harness LICENSE 404). 내부 정본 4개/HEAD1 별도; 신규 5후보 생성 및 재조회 5/5. 일부 README는 기본 브랜치에서 읽은 뒤 HEAD를 확인했으며 pinned README까지 재조회하지 않음. 연구의 실제 성능 증거는 신규 0, 코드는 일부 파일 읽기뿐, 자체 합성 JS만 실행. 검색한 모든 후보/라이선스/테스트/전체 원문을 완전 감사한 것은 아님. 이 연구는 독립 MD 기반 첫 실험 후보를 만들기에 충분한 선행 원리 및 중요한 반례를 제공하지만 우월성 증명이 아님.