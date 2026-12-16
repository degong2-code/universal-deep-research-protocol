# 연구 전략 선택과 안정성 — 2026-12-16

목적: 매 과제 최고점인 프롬프트를 찾는 대신 단일 UDRP.md가 다양한 문제에서 적절한 연구 행동을 선택하고 실패를 복구할 수 있는지 검증. 헌장/출시 조건 불변. 새 Alpha 제작 이전에 기존 연구 및 반대 근거를 확인.

## 실제 조회
- Sclar et al. ICLR 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/6c0e99d736da621403018ca7b32b1a4d-Abstract-Conference.html 초록 L8–11. 일부 당시 오픈 모델의 few-shot 형식 민감성, 모델 간 약한 형식 성능 상관. 현재 UDRP 실험의 편차 원인을 직접 입증하지 않는다.
- Hua et al. EMNLP 2025, https://aclanthology.org/2025.emnlp-main.1006/ 초록 L60–62. 7개 모델·6개 benchmark·12개 템플릿, 정확 문자열 대응 등 평가 방식이 민감성을 과대평가할 수 있음. 의미 기반 평가에서 편차 감소 보고. LLM 평가자의 무편향을 입증하는 것은 아니다. 고정 자산 recall과 동등 기능 증거 분리를 유지하고 blind 쌍 비교·원문 검증을 병행.
- Polo et al. 2024, https://arxiv.org/abs/2405.17202 초록 L3–5. PromptEval은 여러 프롬프트에 대한 성능 분포·분위수 추정, 기존 정답형 benchmark에서 평가 예산 절감 보고. UDRP의 장문 개방형 연구 과제에 추정법을 그대로 적용할 근거 없음. 동일 입력 반복과 의미 보존 표현 변화는 별도 시험으로 구분.
- Jeong et al. NAACL 2024, https://aclanthology.org/2024.naacl-long.389/ 초록 L4–6 및 검색 제공 초록. Adaptive-RAG는 질문 복잡도에 따라 무검색/단일/반복 검색 전략을 학습된 분류기로 선택. 개방형 기술 연구/일반 채팅에 그대로 적용할 수 없으며 UDRP에 분류 모델·학습·API 도입하지 않음.
- Moskvoretskii et al. ACL 2025, https://aclanthology.org/2025.acl-long.319/ 초록 L59–60. 35개 방법, 6개 QA 데이터셋 비교에서 불확실성 추정 방식이 복잡한 파이프라인보다 효율/자기 지식 측정에서 종종 유리하고 QA 성능 유사하다고 보고. 복잡한 전략 선택 체계를 당연히 우수하다고 전제하지 않을 근거. 일반 채팅은 내부 확률 접근을 보장하지 않으므로 관측한 증거 공백으로 판단하는 가설을 유지.
- DSPy GEPA 공식 문서 https://dspy.ai/api/optimizers/GEPA/overview/ L296–303,1230–1261. 실행 trace/텍스트 피드백과 instance별 강점 보존, 검증셋 후보 평가, 예산 종료. 문서가 설명하는 장점을 UDRP 실적으로 간주하지 않음.
- 실제 GitHub gepa-ai/gepa ref a1c0d0339aaac1b547448c3b7f0aa7eab63ecc47 (저장소 이름 gepa-ai/gepa). src/gepa/strategies/candidate_selector.py b983ea02cdf1d393583fcd893137a08e11145505 전체 조회: ParetoCandidateSelector, CurrentBestCandidateSelector, EpsilonGreedyCandidateSelector, TopKParetoCandidateSelector. TopK는 aggregate score로 범위를 제한하고 mapping이 비면 최고 점수로 fallback. tests/test_candidate_selector.py 946518aa67e4ca629a1dacfe5340d2444c96015b 앞부분: mock 상태·최고 점수·seed 재현성. Pareto 테스트 중 valid index 검사만으로 정확한 frontier 속성 전체를 검증하지는 못함. LICENSE a2d71aed19ccc43d94b9c3afe6430da9b2277f32 MIT 형태 허용문 확인. 내부 frontier 계산/전체 엔진/논문 실험 미감사, 테스트 실행 안 함. 실제 API 비용/자동 최적화 없이 후보군 강점과 실패 증거 보존 원리만 참고.

위 논문은 초록 수준 확인이며 PDF 전문/실험 데이터 재분석 아님. 외부 자료가 UDRP의 우월성을 입증하지 않는다. 후보를 합쳐 모두의 강점을 자동 획득할 수 있다고 주장하지 않는다. 구체적인 평가 방법은 [안정성 평가 보조안](../benchmarks/ROBUST_EVALUATION.md).