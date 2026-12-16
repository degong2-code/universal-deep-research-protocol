# 탐색 경로 실측 및 선행 Skill 평가 — 2026-12-16

EVAL-01/RES-02/03. 실제 도구 조회 및 소스 부분 감사. 정식 대조 실험 아님. 이전 [구현 감사](2026-12-16-implementation-audit.md)에 연결한다.

## 1. 탐색 수단 자체의 검증

GitHub 공식 문서 확인:
- https://docs.github.com/en/search-github/github-code-search/using-github-code-search : 기본 브랜치만 코드 검색 가능, 모든 코드가 색인되지는 않음.
- https://docs.github.com/en/search-github/searching-on-github/searching-in-forks : 저장소 검색 fork:true/fork:only와 신형 코드 검색 is:fork를 구별.
- https://docs.github.com/en/search-github/searching-on-github/searching-code : legacy code 검색의 fork 조건과 기본 브랜치 제한은 신형과 구별.
- https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories : 저장소 검색 qualifier 및 archived 등.
- https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax : 경로/저장소 속성 등.

실제 connector 실측 (단일 시점/단일 환경, 낮은 N; recall 비교 아님):

| 경로 | 입력/한도 | 관측 |
|---|---|---|
| repo search | search-first, 10 | 10개, 일반 탐색 알고리즘 등 동음이의 다수 |
| repo search | prior-scout, 10 | 10개, prior-scout 외 nothing-new-under-the-sun 등 후보 |
| repo search | 開源 專案 搜索 AI, 10 | 0 |
| repo search | 开源项目 搜索 skill, 10 | 7개, ZadAnthony/find-everything 등 신규 후보 |
| repo search | search-first fork:only, 10 | 10개, 관련성이 낮은 fork 다수; 직접 특정 원본의 fork 목록과 다름 |
| native code search | research before coding, 20 | 20개, 대체로 일반 문서, 목표 구현 발견에 부적합한 결과 |
| native code search | scout_compose_solution, 10 | 0, 이미 확인한 Repo Scout Skill 내 존재. 0건이 부재 증명 아님 |
| native code search | native feature audit, 10 | 10개, NEWS 등 무관 결과 |
| Repo Scout direct branches | per_page=100 | 10개, 앞선 감사 SHA와 동일한 ccr branch 및 dependabot branches |
| Repo Scout direct issues | state=all, per_page=30 | 10개 반환, 제목상 의존성 갱신, issue/PR 구분 추가 확인 필요 |
| Repo Scout direct forks | per_page=30 | connector allowlist 거부 400; 실제 fork 없음이라고 판단 금지 |

검색어 및 도구에 따라 전혀 다른 결과가 나왔다. 웹과 native repository/code 검색을 함께 쓰고, 이미 발견한 유력 저장소는 commit/tree/file 직접 조회를 수행. 목록 실패는 대체 수단을 기록하고 한계가 남으면 미탐색으로 유지한다. 코드 검색의 부정확한 결과를 GitHub 전체 검색의 결함으로 일반화하지 않는다.

중국어 검색으로 발견한 두 후보 실제 README/LICENSE 조회:
- https://github.com/ZadAnthony/find-everything/tree/fde4c666d66bf653ebbe25e719e052bb8534a8a8 ; README blob 9b69bc1381b22770fc87ec24ccf27b19742037c4, MIT LICENSE 9c2a03a1cdfedd3ce66b6b631fca43664b81eab2. D1. Skills/MCP/prompt/repo 15개 정보원, 레지스트리 기반 확장, CLI/MCP→site search→web, 설치 전 보안 검사 소개. 3개 높은 관련성으로 조기 종료 및 설치 수 기반 SAFE 분류는 심층 UDRP/보안 인증에 충분하지 않음. 코드·실행 미확인.
- https://github.com/wanzhixiao/Search-skills-of-GitHub-project/tree/3ab87e674a64d65f6704520533d7d4fc51866609 ; README fda17b80173b76fd61f2af888c23258bf1962f8b, LICENSE 404. D1, 2021년 작성된 GitHub 검색 qualifier 안내. 최신 공식 문서 우선, 코드 재사용하지 않음.

추가 정보원: PyPI docling 페이지 실제 열기 성공, 페이지 시점은 2026-08-10으로 12월 최신 버전 증명 아님; https://pypi.org/project/docling/. n8n 템플릿 검색 결과 확인 후 직접 열기 실패: https://n8n.io/workflows/19694-classify-and-file-email-pdf-documents-with-gmail-pdfrest-drive-and-claude/ (D0). 검색 결과 수준의 신규 후보 https://github.com/huggingface/hf-discover, https://github.com/modelcontextprotocol/ext-skills (beta spec, 공식 저장소 후보; 설치/호환성/최신 버전 미검증). 이들은 향후 선택적 도구/정보원 지도 연구 후보이지 필수 의존성이 아니다.

## 2. 기존 Skill의 구체적 비교

| 원문 (pinned) | 확인한 부분 | 채택 가설 / 제한 |
|---|---|---|
| https://github.com/affaan-m/ECC/blob/bf100d562a6643406a67a0ec3c63a6b68058112f/.kiro/skills/search-first/SKILL.md | blob 0cfd23063896faddbe71c5a51e7bd264957251b2, 전반부; 현재 repo→패키지→MCP→Skill→GitHub, adopt/extend/compose/build, 승인 구분 | 유명한 대안도 대조군 후보. 사용 권리 추가 확인, 인기 생태계 중심으로 고난도 숨은 구현 누락 가능 |
| https://github.com/orange-clockwork/prior-scout/blob/67299ff88ceb168bb6eb992ba11f06ecb6443f27/skills/prior-scout/SKILL.md | blob a08e168d3a1346e9c100e880785d8027ff6f60ba, 후반부; acquisition 확인, partial vs complete, not reported vs absent vs unknown, 주장 단위 근거 | H03/H05 강화. 링크 성공/스니펫을 원문 확인과 혼동하지 않음. 소수 후보 제약은 UDRP의 깊은 탐색에 강제하지 않음 |
| https://github.com/LpcPaul/tool-scout-skill/blob/fa149b7fd48a771e8b4b4697364fcd36ecd62f32/.claude/skills/tool-scout/SKILL.md | blob 26c0999b2d2c6d3ea652810a09deeeb4345b905d 후반부, MCP registry/Glama/Skills/extension 등, V0/V1, 고정 가중치 | H01/H02, 도구 형태·정보원 다양화. V1 README 적합성만으로 실행/보안/통합을 인증하지 않음 |
| https://github.com/shimo4228/search-first/blob/2d49527a72bd1b2eb86d910c125b12883ddca775/skills/search-first/SKILL.md | blob 3af1f0660d4cfa4f2b9aa7644809605edc7a0d68 후반부, 채택/부분채택/직접 구현, glue 비용, 반례 angle, gap check와 추가 wave | H04/H05 강화. 여러 agent 강제, 고정 wave 상한 및 채택 우선 편향은 그대로 가져오지 않음. 원본 README 검색 결과의 이전 준수율 40% 주장은 실제 실험 원문 미조회 |

새 가설 H08: 실제 정보원 route별 장애/제로 결과를 기록하고 독립적 대체 경로를 선택하면 숨은 자산 발견 가능성이 향상될 것이다. H09: 범용 프로토콜 외에 일반 연구 및 기존 search-first 계열을 강한 대조군으로 둘 때 추가 가치의 입증이 더 엄격해진다. 이는 최종 출시 기준 변경이 아니라 추가 실험 후보이다. 기존 Skill을 설치하거나 원문을 복제하지 않았다.

## 3. BrowseComp 실제 평가 코드

https://github.com/openai/simple-evals/blob/652c89d0ca9df547706735883097e9537d40dc47/browsecomp_eval.py ; blob 4485e8fb84fa7a28eba91c9131a4e534fd7c77fb (146 lines, 전반부 확인). 질문/짧은 정답/자신감, 외부 CSV 및 seed=0 부분 표본, grader model이 정답 동치 판정, 반복 실행 지원. 암호화된 데이터 자체는 내려받거나 열지 않음. UDRP의 독립 holdout 오염 방지와 단답 검색 보조 평가에 참고하되 자산 재사용 및 실행 가치 측정은 별도.

정적 이상 후보: 위 조회본의 grade_sample에서 regex match.group(0)을 반환하고 호출부가 "yes"와 비교한다. 간단한 문자열 검사는 group(0) 형태가 "correct: yes"임을 확인했다(JS 정규식 미니 검사, 원본 Python 실행 아님). 제공된 원본 코드의 평가 흐름을 전부 실행 검증하지 않았으므로 실제 공개 점수 오류로 주장하지 않는다. 채점기의 최소 테스트 및 실제 데이터/코드 버전 고정의 중요성을 보여주는 사례. 코드/데이터의 별도 권리도 재확인 필요.

## 4. 방법론

- https://www.sciencedirect.com/science/article/pii/S0950584920300446 : hybrid search 연구 초록에서 database search와 전후방 snowballing을 조합하는 4가지 전략 확인.
- https://www.sciencedirect.com/science/article/pii/S0950584922000659 : 다른 SLR 복제 연구 초록에서 해당 연구 사례의 primary study 30% 추가 발견 보고 및 borderline/wild-card 후보 제안. 모든 UDRP 과제에서 30% 향상을 의미하지 않음.
- https://doi.org/10.1145/2601248.2601268 : Snowballing 원 연구 후보, 전문 감사 미수행.
- 설계 가설: 불확실하나 높은 가치의 후보를 초기 순위만으로 제거하지 말고 제한적으로 재탐색; 체계적 문헌 고찰과 기술 자산 검색의 차이 고려. 실제 연구 효과는 pilot에서 확인.

## 5. 실제 웹 검색 기록

fast 4개: GitHub code search limitations default branch archived fork GitHub official docs search repositories issues; AI coding agent skill search before build existing implementation search-first ECC github skills 2026; software engineering snowballing guidelines Wohlin multivocal literature review Garousi hybrid search primary source; BrowseComp simple-evals github evaluation benchmark answers exact search OpenAI.
pilot P2 fast 4개: open source local self hosted PDF email ingestion deduplicate attachments document OCR table extraction pipeline paperless ngx docling Korean automation; paperless ngx official documentation mail rules duplicate files checksum OCR languages; docling official documentation pdf table extraction OCR Korean github export structured tables; open source document automation n8n email pdf attachment local OCR structured extraction workflow github.
fast 1개: official MCP registry github registry modelcontextprotocol agent skills specification discovery skills.sh search. PyPI 및 n8n 페이지 직접 조회(후자 실패). 실제 API 조사와 P2 자산은 [P2 reference](../benchmarks/pilot/P2-reference.md)에 기록.

남은 탐색: 다른 언어/패키지/Skill registry 직접 검색, 특정 원본 fork 대체 조회, Prior Scout 등 테스트 및 평가 원본 전체, RepoMind/Weizhena/hyperresearch 실제 구현, 정식 비교 실험. 이번 연구에서 saturation을 판정하지 않았다. 다음은 공개 pilot 실행 및 최소 프로토콜 개발에 필요한 근거 중심으로 진행한다.
