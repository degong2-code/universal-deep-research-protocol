# 발견 누락 및 부분 재사용 안정성 연구 — 공백 중심 제어 가설

2026-12-22 KST / RES-02/03 후속 연구 후보. 사용자 목표: 처음부터 좋은 결과를 얻기 위해 탐색 품질을 높이고 테스트 자체의 반복 비용은 줄인다. 동결 Alpha.4·O/A/B/C/D·기존 실험 기준 및 출시 게이트는 수정하지 않는다.

## 1. 진단과 연구 질문

[O04 C/D/E 감사](../benchmarks/o-pilot.1/O04-E2E-E-RESULT.md)에서 E는 C/D의 현행 패치 Carson 자산을 놓쳤지만 다른 자산을 발견했다. [O02 F/G 감사](../benchmarks/o-pilot.1/O02-LITE-RESULT.md)에서는 같은 핵심 구성을 추천했지만 기존 P2에서 검증한 PaddleDoc 통합 구현을 양군 모두 놓쳤다. 서로 다른 선행 연구에서 중요 후보 회수가 불안정하다. 정확한 실행 trace가 없으므로 각각의 누락 원인을 단정하지 않는다. 기존 [Alpha.4](../protocol/candidates/UDRP-alpha.4.md) (고정 commit ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89, blob 3becdba47360be9830fca96119869572bcbc90c8) §2/4 및 [A-pilot.1](../protocol/o-pilot.1/UDRP-A-pilot.1.md) (동일 commit, blob d040b543490b82a0d1dceb7c5ef8b35926878c6d) 전문을 다시 읽었다. 둘 다 이미 기능 중심 발굴, 다른 개발 정보원, 실제 구현 감사, 중요 공백 후속 검색과 충분/예산/도구 제한 구분을 요구한다. 그러므로 규칙을 길게 추가하거나 새 방법론 파일을 늘리기보다 **핵심 공백의 상태와 종료 판단을 실제 다음 탐색 행동으로 연결하는 제어 절차**가 새 가설이다. 중요 공백의 개선 효과 및 추가 비용은 미측정.

## 2. 외부 실제 구현 및 문헌 분석

| 선행 구현/연구 | 실사 내용 | 가져올 원리 / 도입하지 않을 내용 |
|---|---|---|
| Repo Scout | [기존 실제 소스 감사](2026-12-16-implementation-audit.md) 재사용: query 14개 선택, provider limit 15, stars/archived 필터; 합성 순위 평가, 적합도와 증거 수준 분리, 후보 조합 beam. | 분리된 증거와 조합 판단은 활용. 초기 shortlist에 들어오지 않는 작은/보류된 구현은 현재 설계에서 놓칠 수 있음. 고정 순위/인기/중립 수치로 채택하지 않음. 이전 합성 NDCG는 실제 탐색 recall 우위를 확증하지 않음. |
| DevDex | 기존 구현 감사: 실제 과제 평가에서 검색 성과와 근거 정확도를 분리, 평가 594과제, 실패 및 cutoff 관리. | 발견량 대신 중요 기능 충족과 근거 연결을 따로 관측. |
| Open Deep Research (LangChain, archived) | [prompts.py](https://github.com/langchain-ai/open_deep_research/blob/1b7d2e80db9faa586165c60e09096dbbfd483a64/src/open_deep_research/prompts.py) blob 1d9f5d996a5999e16c6fa2446be179e3aee45bb8, 요청 확인/구체화, 조회 후 공백 판단. 연구자 prompt는 복잡한 조사 호출 상한 및 몇 개 출처/반복 결과를 종료 가이드로 사용. [deep_researcher.py](https://github.com/langchain-ai/open_deep_research/blob/1b7d2e80db9faa586165c60e09096dbbfd483a64/src/open_deep_research/deep_researcher.py) blob 279dbffd9e49e07962fb4e1cfeff79e45adc43e9, L246–262 종료 경로, L290–321 병렬 상한, L332–338 예외 조건에 항상 참인 분기, L511–570 메모 압축 및 길이 초과 시 trimming. | O의 확인/brief 기능과 조회 후 판단을 뒷받침하는 구현 사례. 고정 호출 수·출처 수·유사 결과는 중요한 기능 공백이 남아 있으면 충분성 증명 아님. 압축으로 실패/불확실성을 잃지 않게 한다. 정적 소스 관찰이며 오류 재현/성능 비교는 안 함. |
| STORM | [persona_generator.py](https://github.com/stanford-oval/storm/blob/fb951af7744dab086e34962e9bc6fe878e145f83/knowledge_storm/storm_wiki/modules/persona_generator.py) blob c51dc0cc444ac575ad50a0d7d00cf4fc2628bd5a: 관련 문서 구조로 관점 생성. [knowledge_curation.py](https://github.com/stanford-oval/storm/blob/fb951af7744dab086e34962e9bc6fe878e145f83/knowledge_storm/storm_wiki/modules/knowledge_curation.py) blob d6b892957e5ef2c68d659c294bf64a02c9135b2e, L47–81 회차 종료, L204–245 질의/발췌 제한·중복 처리, L325–393 병행 및 기록. [NAACL 2024](https://aclanthology.org/2024.naacl-long.347/) 저자 평가에서 위키식 문서의 포괄성 개선(10%p). | 여러 관점을 한 번에 확보: 완성품/부분 기능/공식 규칙/실패·제약. 관점 다양성 자체는 독립 근거가 아니며 발췌는 실제 구현 검증을 대체할 수 없음. 저자 평가의 다른 작업이므로 UDRP 이득으로 환산 금지. 별도 에이전트/고정 관점 수 필요 없음. |
| dzhng/deep-research | [src/deep-research.ts](https://github.com/dzhng/deep-research/blob/1f8f3e285bbc23e80b98a66a64effab9069f3ad4/src/deep-research.ts) blob 7d074a1cc496f79267f7afe62af2fc2217be8fbd, 새 지식/후속 질문에서 질의 생성, L208 이후 폭을 줄이며 재귀, L275–292 실패 분기 빈 배열/문자열·URL dedupe. | 발견에서 재탐색. 고정 트리 깊이/폭 대신 의사결정 공백으로 적응, 조회 실패가 빈 결과로 사라지지 않게 보존. |
| Nothing New Under the Sun | [SKILL.md](https://github.com/fahrellgiovanny/nothing-new-under-the-sun/blob/6fe954e507e53b718fe315bf5652c557ff4a94b6/skills/nothing-new-under-the-sun/SKILL.md) blob f966b226fb41e36077a89e981674e9759c52281c, L91–117 재사용→이용→fork→구매→통합→직접 구축 순서와 다축 판단, L157–177 의사결정 가역성, L313–316 반례. 시나리오 검토 파일 blob 6cf52ca808b215ac7689f18ecb547252385e8354는 실제 비교 성능 증명이 아님. | 가역성/결정 비용 및 기능별 결합을 고려. O와 충돌하는 일률 6질문, 첫 실현 가능한 대안에서 다음 tier 탐색 중단, 숫자 confidence 자체를 증거로 인정하는 것 배제. |
| GitHub 검색 문서 | [legacy](https://docs.github.com/en/search-github/searching-on-github/searching-code)는 기본 브랜치, fork 조건, archived 제외, 파일 384KB 미만 등의 제한. [신규 code search](https://docs.github.com/en/search-github/github-code-search/about-github-code-search)는 기본 브랜치, 350KiB, 결과100개, 비전수 및 생성/vendor 파일 제외. 서로 다른 검색 시스템의 제한임. | 중요한 버전은 실제 branch/commit/release/file 직접 확인; 검색 결과 0은 부재가 아님. 모든 검색 채널 방문을 강제하지 않는다. |
| 체계적 문헌 연구 | [Successful combination of database search and snowballing](https://www.sciencedirect.com/science/article/pii/S0950584922000659) 해당 연구 평가에서 검색+참조 추적 시 30% 더 많은 일차 연구 발견, 경계 사례/다양한 판정 고려. | 초기 검색과 발견 후보의 참조/의존성/관련 프로젝트 추적을 결합. 해당 연구 성과를 다른 분야 또는 UDRP recall로 일반화하지 않는다. |

추가 `anirbanbasu/prioris` 파일 트리 127개 관찰(논문 기록/그래프 중심)은 목표와 직접 적합도가 낮아 심층 감사 보류. 제시한 선행 구현의 실행·통합 또는 재사용 권한 확정 없음.

## 3. 기존 O02 누락에 대한 국소 진단: 실제 GitHub 저장소 검색

아래는 F/G 재실행이나 블라인드 대조가 아니라, 이미 관측된 공백을 가지고 다른 검색 구성을 실제 조회한 사후 진단이다. 원래 실행의 전체 query/결과 로그가 없으므로 동일 검색 도구/색인/순위 재현이라고 주장하지 않는다. 각 질의 반환 범위 상위 15개.

| 질의 | 이번 관측 | 중요 후보 |
|---|---|---|
| `"email" "PDF" "OCR" in:readme` | 대형 PDF/OCR 프로젝트 중심 | 아래 세 후보 모두 상위 15개에서 미관측 |
| `"mail ingestion" "attachment" in:readme` | 이메일 수신 및 첨부파일 기능 중심 | PaddleDoc 10위, jmap-paperless 12위, papra-mail-ingestion-sidecar 13위 |
| `"email attachments" "hash" in:readme` | 보안/포렌식 관련 결과 다수 | 세 후보 모두 상위 15개 미관측 |

반환 목록(관측된 순서; 동적 색인 결과):
- `"email" "PDF" "OCR" in:readme` (top 15): 1 opendataloader-project/opendataloader-pdf; 2 datalab-to/marker; 3 alam00000/bentopdf; 4 datalab-to/chandra; 5 docling-project/docling; 6 datalab-to/surya; 7 xberg-io/xberg; 8 WZBSocialScienceCenter/pdftabextract; 9 RD17/ambar; 10 TheJoeFin/Text-Grab; 11 lumina-ai-inc/chunkr; 12 CoderWanFeng/python-office; 13 public-apis/public-apis; 14 CVHub520/X-AnyLabeling; 15 datalab-to/indra
- `"mail ingestion" "attachment" in:readme` (top 15): 1 baruchiro/paperless-mcp; 2 moaljumaa/mailmomo-oss; 3 romanrav1980/CrimsonAutomatization; 4 pvries86/handl; 5 jomosen/mail-ingest; 6 natesanshreyas/mail-ingestion-pipeline; 7 vwt-digital/ews-mail-ingest; 8 evpashdev/ews-mail-ingest; 9 dodarshancode/skonto-optimization; 10 bl0rb/PaddleDoc; 11 cs3gallery/openclaw-inbox-assisant; 12 jloh/jmap-paperless; 13 tobiasdolfen/papra-mail-ingestion-sidecar; 14 sjuberrafik-clgx/zumasia-mailbox; 15 manhgdev/temp_mail_js
- `"email attachments" "hash" in:readme` (top 15): 1 TheresAFewConors/Sooty; 2 r38y/postmark-mitt; 3 MalwareCube/Email-IOC-Extractor; 4 merces/aleph; 5 LogRhythm-Labs/PIE; 6 Synta-ai/n8n-mcp-workflows; 7 doomedraven/VirusTotalApi; 8 n24q02m/email; 9 yogsec/Digital-Forensics-Tools; 10 hopsoft/universalid; 11 sroberts/malwarehouse; 12 adminlby/Hong-Kong-Fire-Documentary; 13 burtlo/yard-cucumber; 14 hunters-sec/CVE-2025-43300; 15 er-arunyadav/User-Management-Admin-Panel

### 소스 확인에 따라 달라지는 재사용 판단

- **PaddleDoc, 기존 누락 후보 회수.** [mail-ingestion.md](https://github.com/bl0rb/PaddleDoc/blob/37dbd1fb6a0e0082c23273b9356c0088ce8d770b/docs/integrations/mail-ingestion.md), blob 0f67367adfae0f5dfb425a4f790e1b1d2b923092. 문서상 raw RFC822 입력 API, 원본 DB 저장, 메일 SHA256 dedup 및 지원 첨부별 OCR job 연결. 이전 P2 구현·테스트 감사(D2)와 연결. 메일 전체 해시와 첨부파일 해시는 별개이며 이 API는 자체 독립 IMAP 수신기와 같지 않다. 외부 연동 경로를 가정하지 않는다.
- **papra-mail-ingestion-sidecar, 신규 부분 구현.** [README](https://github.com/tobiasdolfen/papra-mail-ingestion-sidecar/blob/4411e4059ac852b5da61899ead9894f6556c3e1d/README.md) blob 83737a56aaacad0e58b0c20b48377985bebc7397, GitLab 원본의 GitHub mirror로 소개. [src/index.ts](https://github.com/tobiasdolfen/papra-mail-ingestion-sidecar/blob/4411e4059ac852b5da61899ead9894f6556c3e1d/src/index.ts) blob 9288d2b05cffa3a4e44e3d07d4f641dabb95c6df. L49–60 MIME 첨부를 설정 디렉터리에 기록, L78–94 전달 오류 catch 후 로그만 남김, L97–129 이후 Seen 및 선택 이동 처리. 파일명 그대로 경로 구성, 동명 파일 충돌·해시/중복 방어·안전 경로 미확인. 실패에도 완료 표시 가능한 정적 결함 후보. 보안 제약상 웹훅을 사용하지 않고 파일 출력 구현만 참고 가능; 완료/재시도/원본 보존 계약 수정 필요. D2 정적 확인이며 실행 보장 아님.
- **jmap-paperless, 신규 부분 구현.** [README](https://github.com/jloh/jmap-paperless/blob/962c41a90f3ef40e2a7f8a611bd3cd1077dd41a4/README.md) blob 099b045fa2a0807ac69f2e31bb549992a2c6d5da. [main.go](https://github.com/jloh/jmap-paperless/blob/962c41a90f3ef40e2a7f8a611bd3cd1077dd41a4/main.go) blob efcc30dc8b3f3be97ec6680bae2fc47af307a9c4, L109–154 JMAP mailbox 분류와 부분 실패, L157–194 실제 attachment download→Paperless API multipart POST, L203–223 HTTP 성공·실패 분기. [main_test.go](https://github.com/jloh/jmap-paperless/blob/962c41a90f3ef40e2a7f8a611bd3cd1077dd41a4/main_test.go) blob aa779e7c7add61013443d1a95102756f60776d1f, L147–183 fake 서버 PDF 필터/첨부 일부 400/503 실패와 라벨 처리 assertion. HTTP 2xx 수신을 실제 문서 등록/원본 보존 성공으로 확인하지 않으며, 일부 성공 후 재시도 시 중복 가능(파일 단위 지속 상태/해시 확인 필요). 일반 IMAP이 아닌 JMAP 전제. D2 실제 코드·테스트 파일 확인, 미실행. 두 신규 후보의 README 기재 라이선스 MIT는 LICENSE 원문/전체 의존성과 함께 정식 재사용 전에 확인할 것.

**결론 변화:** F/G의 Paperless+Docling+Tesseract 핵심 구성 자체를 뒤집을 근거는 아직 없음. 그러나 G에서 별도 구현으로 제안한 격리 수신기는 프로토콜에 맞는 기존 소프트웨어/부분 구현을 먼저 비교해야 한다. 메일 수신/완료 처리 로직 모두 처음부터 만들 이유가 줄어들 가능성이 있으며, 원본의 안전한 영속화·해시 중복 방어·처리 완료 확인·네트워크 경계·실문서 정확도는 여전히 검증/개발 필요. 새 자산 발견을 곧바로 추천 변경이나 개발 절감 실측과 혼동하지 않는다.

## 4. 개선 후보: 중요 공백 제어(Discovery Gap Control, 가칭)

실행 규칙 변경 전 검토용으로만 제안한다. 다음은 **새 조사 프로토콜이 아니라 기존 지시의 실행 접점**이다.

1. 요청에서 중요한 결정/하위 기능과 필수 제약을 파악한다. 상태는 검증된 재사용 가능 / 조건부 후보 / 공백 / 접근 불가 / 불충족 등으로 구분하고 근거를 짧게 연결한다. 수치 점수나 장문의 장부는 필수 아님.
2. 첫 탐색에서 완성형 해결책과 결정적인 부분 기능을 함께 고려한다. 후보가 발견되어도 실사하지 않은 인터페이스·버전·안전 요구사항은 공백으로 유지한다.
3. 다음 행동은 가장 큰 미해결 결정의 성격에 따라 선택: 발견 부족→기능/입출력/개발자 표현/다른 도메인·정보원/관련 프로젝트로 탐색 축 전환; 검증 부족→버전/소스/테스트·반례/권리 확인; 접근 실패→허용된 대체 경로; 해결→다른 공백. 같은 원천의 반복 발췌는 독립 근거가 아님.
4. 특히 **직접 개발이라고 결론 내릴 기능** 및 **현행 규칙/버전·필수 보안**에 대해 마지막으로 높은 가치의 미확인 경로를 점검한다. 이미 충분히 검증된 기능은 재탐색하지 않는다. 중요성이 낮은 모듈, 이미 해결된 경로 등은 건너뛸 수 있다. 사용자의 시간/조회 상한을 지키며 후속 가치가 없거나 막혔으면 중단.
5. 종료: SUFFICIENT(핵심 결정의 근거 확보, 남은 공백이 권고를 바꾸지 않거나 조건부 결론으로 경계 설정), BUDGET_LIMIT(사용자/도구 예산 소진), ACCESS_LIMIT(필수 자료 접근 제한), USER_CONSTRAINT(권한 등 실행 제약). 복수 이유 기록 가능. 해결되지 않은 중대 공백이 있으면 확정 권고/직접 개발 불가피성 주장 금지. 형식은 연구 목적에 맞게 축약 가능.
6. 최종 보고에는 실질적으로 바뀐 결정, 중요한 남은 공백 및 탐색/증거 한계만 노출한다. 내부 반복 목록과 전체 후보 표를 항상 장문으로 출력할 필요 없음.

### 짧은 예시

| 결정 | 기존 F/G 상태 | 이번 진단 | 다음 가치 |
|---|---|---|---|
| 자체 호스팅 문서관리/PDF 분석 | 주요 후보 조건부 확보 | 반복 검색하지 않음 | 실자료·격리 검증 |
| 격리 이메일 수신 | G 직접 모듈 제안 | 두 부분 구현 실제 코드 발견 | 프로토콜 호환성, 원본 영속화/완료 확인 |
| 메일→OCR 통합 기존 자산 | F/G 중요 누락 | PaddleDoc 다시 회수 | 별도 수신기·첨부 해시 검증 필요 |
| TFT 현행 규칙/패치 | E 현행 구현 누락 | 과거 감사에 기초한 별도 사례(이번 새 탐색 아님) | 실제 패치명/branch/tag/commit/데이터 버전 확인 |

### 검증 전략(비용 우선이 아니라 품질 유지와 반복 비용 억제)

- 지금: 위 사후 국소 진단(L0/L1). 동일 F/G 두 개의 전체 연구 재요청 없음.
- 다음: 기존 자료로 2~3개의 경계 시나리오를 사전 고정: 이미 유력 추천이 있지만 빠진 중요 부분 구현; 유명 저장소가 있으나 현행 패치 불일치; 검색 접근 실패/필수 제약 미확인. **새 모델 실제 회수 성능은 미측정**. 짧은 다음 탐색 판단/출처 카드로 기능별 오류 먼저 확인한다. 사전 정답 노출 사례는 개발용으로만 사용하고 독립 효능 검증으로 집계하지 않는다.
- 이후: 실제 새 자연 요청(L4)에서 핵심 누락·부분 재사용·검증 수준·구현 추천 영향·사용자 마찰을 기록한다. 신규 개선 후 혼재하거나 핵심 누락 재발 시 소수의 대조 L2/L3. 정식 출시에는 독립 holdout·반복·다모델·원래 게이트 필수. 
- 측정: 알려진 중요 자산 회수(~정답 금본이 있는 해당 사례만), 누락으로 바뀐 결정 수, 새 중요 후보 수, D1/D2 구분 오류 및 필수 제약 위반, 실제 관측 가능할 때 검색/조회/실행 시간과 사용량. 회수 분모가 불명확하면 실제 recall/완전성 수치 주장 금지.

## 5. 감사 및 한계

이번 외부 발견 질의: 웹 검색 11개, GitHub 저장소 검색 3개, 합14. 외부 직접 조회 요청 32개(파일·트리·커밋 메타데이터·웹 원문 open/find, 마지막 4개 기존 확인 문서 재조회 포함; 고유 출처 수 및 검색 엔진 내부 호출량과 다름). 프로젝트 자체의 기존 연구·상태·프로토콜 원문 8개 별도 읽기. 조회된 주요 소스와 blob 식별자는 표에 보존; 신규 후보 파일의 직접 확인 성공. 기존 감사 자료도 재사용. 코드 설치·실행·외부 사용자 데이터 전달 없음. GitHub UDRP 연구 기록만 갱신. 실제 토큰·비용·시간·모델 라우팅 trace와 독립 성능 측정 없음. 
종료: 코드 기반 선행 방식 여러 개 및 O02 사후 진단으로 새 후보의 설계 근거 확보, 더 넓은 검색 영역 및 새 독립 검증은 이후 연구. 이 사례는 공백 중심 탐색의 가능성을 보여주지만, 탐색 방법의 독립적 우수성 또는 누락 제거/토큰 절감은 입증하지 않는다. 정본/기존 동결 실험/프로토콜 출시 상태 불변.
