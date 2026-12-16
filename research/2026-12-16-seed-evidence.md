# 최초 연구 — 평가와 기존 구현 탐색

2026-12-16 KST. 초기 로컬 패키지의 근거·검색 기록 정리본. 성능 입증 또는 확정 프로토콜 아님.

## A. 방법론·평가 자산

| ID | 원출처 | 확인 범위·활용 후보 | 남은 검사 |
|---|---|---|---|
| M01 | https://doi.org/10.1186/s13643-020-01542-z | D1 PRISMA-S 검색 과정 보고 | 체크리스트 전용/기록 비용 |
| M02 | https://doi.org/10.1145/2601248.2601268 | D1 초록 Snowballing | 전문·재현 연구 |
| M03 | https://www.sciencedirect.com/science/article/pii/S0950584918301939 ; https://oulurepo.oulu.fi/handle/10024/27678 | D1 MLR 논문/회색문헌 포함 | 선정·품질 기준 |
| E01 | https://openai.com/index/browsecomp/ | D1 1,266개 어려운 정보 발견 문제 | simple-evals 태스크·채점·권리·오염 |
| E02 | https://arxiv.org/abs/2506.11763 ; https://github.com/Ayanami0730/deep_research_bench | D1 DRB I | 실제 rubric/채점 |
| E03 | https://agentresearchlab.com/benchmarks/deepresearch-bench-ii/index.html ; https://arxiv.org/abs/2601.08536 | D1 DRB II 132 expert reports, 9,430 rubrics, 발견·분석·표현 | 데이터·채점·권리 |
| E04 | https://arxiv.org/abs/2606.07297 ; https://github.com/eyuansu62/agent-retrieval-bench | D0~D1 SWE-Explore/Agent Retrieval Bench | 실제 공개 과제·환경·권리, 저장소 내부 탐색과 신규 저장소 발견 구별 |
| E05 | https://ijcai.org/proceedings/2026/48 | D0 ResearchEnvBench | 실행 재현 평가 후보 |

## B. 실제 조회

- LangChain Open Deep Research: https://github.com/langchain-ai/open_deep_research/tree/1b7d2e80db9faa586165c60e09096dbbfd483a64 (2026-08-10 UTC). LICENSE MIT blob 82dc7c43f7ba98b72ac619ebfe7599576dc3ce7f. prompts.py blob 1d9f5d996a5999e16c6fa2446be179e3aee45bb8, configuration.py blob 1c5bac9e9d6134b917e98ccc75cdbf862900586e 일부 실제 조회(D2). web main의 deep_researcher.py 일부는 commit 미확인. 광범위→공백→세부 검색, 연구자/감독자, 출처 보존, 개별 탐색 횟수/유사 결과 기반 종료와 supervisor 별도 상한. 숨은 구현에서 조기 종료 위험은 검증할 가설이지 입증 아님. 상태전이·압축 손실·실행·평가 추가 감사.
- hec-ovi/research-skill: https://github.com/hec-ovi/research-skill/tree/109589751168ab42f929f3cd1741bd2946b4880b (2026-07-23 UTC). LICENSE MIT blob 307ae2005042948c32528cc818837549559b9c61, SKILL.md blob 4a0ef3b511cfebf5d2427f5d91a8ffa448c03481 앞부분 D2. 프로젝트 인덱스/요약/본문 점진 로딩, 필요한 경우 신규 조사, 반대 근거 탐색 및 저장 확인. 단독 Markdown을 유지하고 저장소·서브에이전트 선택. 실제 벤치마크/테스트 미실행.
- Weizhena/deep-research-skills: https://github.com/Weizhena/deep-research-skills/tree/6ce38f60e3f8b22502c29873f96503a4e0c5addb (2026-08-23 UTC). LICENSE MIT blob 57d6df8dfc71cd3e6b35fd6c2776084843f2d73b. README 원문 D1, 루트 SKILL.md 404. 범위 지도 및 구조화 후보, 실제 경로 미확인.
- jordan-gibbs/hyperresearch: https://github.com/jordan-gibbs/hyperresearch/tree/ea74a73af425b7ab855864be9fdb6355de90d2bd (2026-12-08 UTC). LICENSE MIT blob 5edb3e9e4946f2768e5be22a2731d0592f970d73. 초기 D0~D1 지속 연구 지식 및 평가 후보. 다음 보고서에서 README 추가 확인.

D0 추가 후보: https://github.com/KalarisLabs/research-agent-skills, https://github.com/WenyuChiou/ai-research-skills, https://github.com/Orchestra-Research/AI-Research-SKILLs, https://github.com/ielab/skim-search-agent, https://github.com/DCC-BS/deep-research-evaluation (웹 본문 실패), GPT Researcher, STORM, dzhng/deep-research, OpenResearcher, DeerFlow. 실제 소스 감사 미수행.

## C. GitHub 사각지대

https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories ; https://docs.github.com/en/search-github/searching-on-github/searching-in-forks ; https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax ; https://docs.github.com/en/enterprise-cloud@latest/search-github/github-code-search/about-github-code-search (직접 조회 실패). Repository와 code search의 범위/조건이 다름. 기본 브랜치 색인 제한과 fork 조건은 공식 본문 재확인 필요. 웹, native repo/code, branch/fork/release/dependency 직접 추적 조합을 실험한다.

## D. 가설

최소 검색 감사 기록, 직접·부분·인접·실패 해법 탐색, 선택적 조사자 분리와 단일 모델 fallback, 기존 증거의 시점/검증 범위 확인 및 점진 조회, 구현 발견·재사용 준비도·실질 의사결정 개선 평가. 고정 검색 개수 또는 유사성에 의한 종료는 독립 실험. 외부 구현을 직접 복제하거나 설치하지 않음.

## E. 실제 초기 검색 기록

웹 fast 2개 배치 10개 질의:
1. PRISMA-S search reporting guideline PRESS peer review search strategies systematic review
2. Wohlin guidelines snowballing systematic literature studies software engineering Garousi multivocal literature review
3. DeepResearch Bench II benchmark deep research agents citation evaluation BrowseComp research evaluation
4. GitHub open deep research langchain research agent prompts supervisor search reflect tool
5. GitHub AI deep research agent code discovery repository search technology scouting benchmark research agent
6. BrowseComp OpenAI benchmark hard to find information official paper
7. GitHub repository discovery benchmark natural language software repository recommendation RepoSearch benchmark finding github repositories software reuse
8. GitHub search repositories code search limitations official documentation forks search topics
9. AI agent skill research github deep research skill codex claude code implementation discovery open source research workflows
10. deep research agent benchmark software engineering technical research code repository discovery reuse agent benchmark

웹 열기 7개: LangChain prompts/deep_researcher, hec-ovi README, Weizhena README, DRB II(성공), DCC-BS benchmark 및 GitHub code search limits(실패). API 4개 repo commit/LICENSE 및 일부 파일. 비영어·패키지·전문 학술 DB·fork/issue/인용 확장, 실행·채점 미수행.

원본 로컬 초기화 패키지 v0.1의 상세 기록은 별도 보존. 이 파일은 핵심 출처·증거·범위·가설·검색 기록을 유지한 정리본이다. 차별점은 개발 자산의 발견·권리·검증·재사용 효과이며 추가 조사 후 최소 규칙으로 설계한다.
