# 연구 결과 감사 비용 및 인용 근거 검증 — Evidence Card 연구
2026-12-26 KST. UDRP 내부에서 실제 필요한 평가 효율 개선 과제를 자체 연구한 기록(L4 성격의 사용 사례, 사용자 별도 자연 과제 제출 또는 독립 비교 아님). [DGC 사전 계획과 결과](2026-12-23-dgc-local-result.md), [계층형 평가](2026-12-22-evaluation-efficiency.md), [기존 구현 감사](2026-12-16-implementation-audit.md) 계승. 정식 후보/평가 축/출시 게이트 수정 없음.

## 1. 문제와 목표
기존 UDRP의 결과 품질은 높아야 하지만 독립 연구마다 모든 링크·원문을 다시 검증하면 평가 자체가 비싸다. 연구 보고서에 URL·commit·파일·근거가 있더라도 다음은 서로 독립이다.
- 해당 원문에 도달할 수 있는가, 이전 확인과 동일한 스냅샷인가?
- 실제 근거 위치/발췌가 존재하는가?
- 그 근거가 **해당 주장**(범위·버전·조건·수치·제한)을 뒷받침하는가?
- 결정적 요구사항 중 검증한 범위 바깥의 중요한 누락이 없는가?
- 테스트 파일을 읽었는지, 실제 실행/적용을 했는지?

성공 조건: 기존 공개 구현·연구의 실제 방법을 확인하고, 반복 전체 보고서가 아닌 결정적 주장 중심의 근거 감사와 재사용 절차를 고안해서 실제 이전 보고서의 자료에 적용. 사용자 추가 조작·프로그램 설치·외부 비용 없이. 전 세계 원문을 전수 검증한다는 목표 없음. DGC 적용: 이미 감사한 DevDex의 URL·검색 결과 평가를 재사용; 새 공백은 출처의 동일성/주장 의미/누락 분리이므로 기존 범용 연구 프로토콜을 다시 검색하지 않음.

## 2. 선행 자료 및 실사

### A. 출처·파일 동일성 및 결정적 검사 (직접 적합)
**[Evidence Ledger](https://github.com/jinxuansama/evidence-ledger)**: 검색 결과에서 발견한 소규모 프로젝트(웹 페이지 관측 당시 0 stars). 초기 목적 중심 GitHub 질의의 상위15에 미관측. 저 유명도 자체는 성능과 무관. README v0.1.1 설명, Python 3.10+ 오프라인·외부 모델 없이 출처 스냅샷/claim ID 연결. 고정 commit `0f365318428572ca6a097ef3f1bef3b29e17658c` 실제 파일:
- [core.py](https://github.com/jinxuansama/evidence-ledger/blob/0f365318428572ca6a097ef3f1bef3b29e17658c/src/evidence_ledger/core.py) blob `57060dc8109b28945c23728e9fdf1c448bd72dd5`: L64–92 manifest 및 중복/입출력 충돌, L95–126 경로/UTF-8/파일해시 확인, L129–151 주장 ID·관측/해석·정확한 발췌·해석 rationale; L153–171 draft marker와 ledger 연결. 무인용 문장 또는 전체 주장 텍스트 의미는 확인하지 않음. marker가 없거나 미사용 claim은 warning이고 오류만 없으면 report ok. **provenance_ok는 사실/관련성/함의의 통과가 아니다.**
- [tests/test_audit.py](https://github.com/jinxuansama/evidence-ledger/blob/0f365318428572ca6a097ef3f1bef3b29e17658c/tests/test_audit.py) blob `ee3de0884f9a35e2ab23c1c1c42fb67ce54223de`: L34–55 수정된 파일/없는 발췌/미등록 ID/경로 탈출 검사. L153–164는 사실과 무관한 주장 텍스트를 넣어도 출처 검사가 통과하는 것을 의도적으로 확인하는 테스트. 테스트 코드 존재의 확인, 실행 미수행.
- [LICENSE](https://github.com/jinxuansama/evidence-ledger/blob/0f365318428572ca6a097ef3f1bef3b29e17658c/LICENSE) blob `4c588d9db9639ea2fd9adb4c3963299f1c2dffd6` 실제 MIT 본문. 외부 원문 저작권/저장·재배포 권한은 별개.
- 활용: 해시 + 원문 위치 + 명시 claim ID의 설계는 직접 적용 가능. 이를 별도 프로그램/mandatory workflow로 요구하지 않는다. 향후 승인된 로컬 대량 감사에서 라이브러리 채택을 검토할 수 있음. 현재는 ChatGPT/GitHub 파일 pin 및 기존 감사 기록으로 동일 목적의 핵심 일부 충족.

### B. 근거 문장 후보 추출과 의미 검토
**[AnchorCite](https://github.com/ali1051/anchorcite)**, commit `f77d1aab98a66bc0147051290241f5c85886ab85`. README에 문장 단위 위치, hybrid 검색, NLI scorer. 
- [anchorer.py](https://github.com/ali1051/anchorcite/blob/f77d1aab98a66bc0147051290241f5c85886ab85/src/anchorcite/anchorer.py) blob `23def0868379a9814e972c3d3dfc9c34f81723cf`: 원문 hash 캐시, L139–153 verbatim/near-verbatim 우선, L155–199 후보 검색/문장+문맥 점수·실패 처리, L202–249 임계값/후보 선택 및 위치 반환. 문맥 점수와 짧은 발췌 중 큰 점수를 활용하므로 실제 반환한 위치 하나가 문맥 전체의 근거를 항상 포함한다고 단정할 수 없음.
- [scorers.py](https://github.com/ali1051/anchorcite/blob/f77d1aab98a66bc0147051290241f5c85886ab85/src/anchorcite/scorers.py) blob `c2ac81dff25924936fa4895f9aa1f3ae678fd525`: L66–83 lexical fallback은 토큰 커버리지 점수, L119–143 NLI 모델 로딩, L176–198 의존성 미비 시 lexical fallback. 문장 유사성은 참/거짓 판정이 아니며 임계값(WiCE 기반 주석)과 코드는 한국어 기술/규칙 검증의 정확도를 인증하지 않는다. MIT 표기 README/웹 확인 수준(라이선스 원문 미조회). 설치/실행·성능 추정 없음.
- 활용: 후보 위치 좁히기 및 재사용 가능한 source-local 인덱스 개념. 사용자에게 모델/의존성을 필수화하거나 lexical score를 검증 점수로 사용하지 않음.

**[ALCE](https://arxiv.org/abs/2305.14627)** (2023, 논문 초록 및 코드): 기존 평가에서 문장과 결합된 인용의 지원/불필요한 인용 구분. [eval.py](https://github.com/princeton-nlp/ALCE/blob/246c476a4edfc564266b7346b6e29ef4861ae937/eval.py) blob `4d62b5a7bbfdc14a14226733c768e72f73444a95`, L301–324 NLI 모델 및 데이터 계약, L350–417 인용 없는 문장/범위 오류, 정답 지원 및 복수 문헌 결합·불필요성 평가. 실제 모델 실행 및 권리 미확정. 문헌/발췌가 제공되는 벤치마크와 버전별 코드/실험·최신 API를 감사하는 UDRP는 조건 다름. 수치 점수·문장단위 전체 NLI 실행을 그대로 도입하지 않고, 원출처를 공유하는 여러 인용은 독립 증거가 아니라는 기존 원칙에 연결한다.

### C. 심층 연구 보고서의 실제 출처 평가 연구 (이번 신규 발견)
**[Cited but Not Verified](https://arxiv.org/abs/2605.06635)** (2026-05-07 preprint). 원문 §3.2–3.4, §4.3, §5 표본 확인. 14 LLM/130개 연구 질의, Markdown AST→claim/citation 쌍, URL 접근/주제 관련/사실적 지원을 별도 평가. 사실 검사는 판정자 LLM 및 일부 사람 검토로 보정. 논문 표/서술에서 두 모델의 최대 API 도구 호출 설정 2→150 비교 시 Fact Check 값은 GPT-5.4 79%→17%, Claude Opus 4.6 80%→58% 정도 하락(반올림값 차이 평균 약 42%p). 해당 연구 조건과 판정 지표의 결과이며 다른 모델의 호출 수/UDRP의 최적 탐색량을 증명하지 않음.
- 유용: 문서가 열린다고 관련/사실 지원을 의미하지 않음. 중복 URL을 먼저 모아 재사용하고 각 claim 관계 검토.
- 한계: 문장 분절·문단 마지막 인용의 역귀속 가정, 5,000자 절단의 관련성 평가, 판정자의 편향 및 blocked/unknown/contradiction 처리 차이. preprint 특정 조건; 구현 공개 저장소는 이번 검색에서 확보 못 함. UDRP에서는 실제 접근 불가와 사실 반증·미검증을 분리하고 고정 파일/해시 확인 유지. 절대적 검색량 감소나 정식 출시 기준 변경 근거 아님.

기타 발견 후보: sourcecheck(학술 문헌 중심), deltasci(식별자·메타데이터), ethos(문서 위치·표), lychee(Markdown 링크 검사), hyperresearch/academic-research-skills 등. 검색 결과 수준 D0, 이번 범위에서 코드/실행 미확인. 전용 링크 검사만으로 중요한 주장 의미 검증에는 불충분하므로 핵심 공백에 관련한 세 구현에 직접 조회 집중.

## 3. 실제 이전 보고서 참조에 대한 감사 시연
[12-23 DGC 결과](2026-12-23-dgc-local-result.md)의 Software Release Radar 고정 commit `4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb` 아래 파일 3개를 파일별 한 번씩 실제 재조회. 반환 blob SHA의 이전 기록과 일치 및 관련 줄 범위에 지정 식별자가 실제 있는지 JS 자체 문자열 검사. 소스 원문/외부 프로그램을 실행하지 않았고 Git blob hash는 도구가 반환한 식별자를 비교(별도 Git 해시 재계산 아님). 4개 실제 제한된 코드 주장(E1/E3/E4/E6) 및 의도적 반례 3개(E2/E5/E7)를 **이 회차 평가자가 구성**. 실제 보고서 오류 3개라는 뜻 아님. 동일 근거를 잘못 인용한 경우를 보이기 위한 개발용 사후 진단. 의미 판단은 현재 AI가 원문 로직을 읽고 판단한 것으로 자동 entailment 실행 또는 독립 블라인드 채점 아님.

| 파일 | 이전 blob = 이번 blob |
|---|---|
| [radar/advisories.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/advisories.py) | bf48270a5351b190171813528b208bf632001868 |
| [radar/github.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/github.py) | 32ae60dbc887447776d64ef5ce8d4f7977b68db2 |
| [radar/scheduler.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/scheduler.py) | 6536dd1020c399fcc74ab828c0db26b851648e04 |

| ID | 주장 | 근거 위치 | 식별자/위치 확인 | 의미 검토 |
|---|---|---|---|---|
| E1 | 공개 보안 공지는 저장소별 API에서 제한된 단일 조회로 확보한다. | radar/advisories.py L101–107 | 일치 | SUPPORTED_STATIC |
| E2 | 같은 경로가 100개를 초과하는 모든 공지를 페이지 순회로 회수한다. (의도적 반례) | radar/advisories.py L101–107 | 일치 | CONTRADICTED |
| E3 | 이 공지 갱신 경로는 non-GitHub forge를 제외한다. | radar/advisories.py L110–114 | 일치 | SUPPORTED_STATIC |
| E4 | GitHub release 모드에서 prerelease 제외 옵션일 때 latest 릴리스 API를 사용한다. | radar/github.py L596–601 | 일치 | SUPPORTED_STATIC |
| E5 | 태그 모드도 동일한 안정판 필터를 적용한다. (의도적 반례) | radar/github.py L581–594 | 일치 | CONTRADICTED |
| E6 | 동일 스케줄러에서 릴리스 확인·대기 알림 처리와 공지 갱신이 연결된다. | radar/scheduler.py L30–39 | 일치 | SUPPORTED_STATIC |
| E7 | 개별 신규 보안 공지가 사용자에게 알림으로 발송되는 것이 검증되었다. (의도적 반례) | radar/scheduler.py L30–39 | 일치 | NOT_ESTABLISHED |

E1/E2는 같은 파일 및 조회 구문을 사용하지만 E2의 전수 페이지 순회 주장은 확인된 함수의 단일 반환 구조와 어긋남(L31 최대100, L101–107). E5는 tag branch 첫 tag 반환으로 동일 prerelease 제외 조건을 적용하지 않음. E7의 갱신 호출이 개별 공지 알림 발송을 직접 입증하지는 않으며 이 파일로 미확정(반증 아님). 
**실제 3회 조회, 7개 식별자·위치 모두 확인, 의미상 4개 static support/2개 반증/1개 미입증.** 미리 반례를 넣었으므로 비율은 정확도/실패율이 아님. 해당 7개에 대해 동일 소스 재조회 없이 의미를 별도로 검토할 수 있었음. 비교할 반복 조회 실험 없이 7→3을 시간/비용 절감률로 환산하지 않는다.

## 4. UDRP에서 사용할 저마찰 Evidence Card 후보
사용자의 결과를 만드는 본 연구는 그대로 수행하고, 실제 실사 시 중요한 주장과 그 근거를 함께 기록한다. 별도 긴 구조/모든 문장 ID를 강요하지 않는다. 핵심 결정이 달라지는 주장 및 중요한 반례 중심. 기존 D0~D4는 그대로이며 아래는 독립 확인 상태(등급 추가 아님).

| 최소 기록 | 목적 |
|---|---|
| 결정적 주장 + 조건/범위 | 후보 채택·배제·직접 개발·최신성·필수 제약 등 결론 연결 |
| 원출처 + 기준일/버전 (가능 시 commit, 파일, 줄/섹션, 반환 digest) | 동일성 및 재조회 경로. 권리 없는 전체 원문 저장 금지 |
| 확인 상태(접근/동일성, 근거 위치, 의미) | 접근 제한·유사 내용·지원·반증·미입증을 별개로 구분 |
| D0~D4 및 확인되지 않은 사항 | 테스트 파일과 실행·실제 효과 분리 |
| 결정 영향/필요한 다음 검사 | 중요 미해결 공백(DGC)과 연결 |

예: E1 — advisories.py 고정 commit/파일/줄; access+blob match, 위치 확인, static support(D2); 조회 범위 제한 있으므로 전수 공지 보장 금지, 다른 forge 보완이 실제 요구라면 추가 연구. 
원천과 동일한 주장·조건·버전까지 예전 직접 검증이 있으면 근거 재사용. **같은 URL/커밋이라도 새로운 주장, 다른 적용 범위, 현행성을 요구하거나 상충 근거가 있으면 의미 또는 최신성 검증을 다시 수행.** blob 일치만으로 실제 최신 운영 판정 금지. 원문 접근이 막혀도 조회 실패를 숨기거나 자동으로 거짓으로 처리하지 않음. 핵심 필수 조건이 미확인인 경우 단일 점수로 상쇄하지 않음.

운영: (1) 사용자에게 중요한 결정을 기준으로 비교 카드 선택 (2) 원출처/고정 ref를 중복 제거해 한 번 조회하고 자료 동일성/위치 확인 (3) 카드별 의미 검증 (4) 미해결·미발견·반례 및 실제 실행 여부 검사 (5) 새 중요 공백만 DGC로 추가 탐색. 여러 문헌이 필요하면 공동 근거와 독립성 구분. 인용 표시 없는 중요 주장도 확인 대상이지, trace를 예쁘게 만드는 도구가 아님.
현재 **새 소프트웨어 구현 불필요**, 기존 GitHub 도구/원문/기록으로 최소 카드 사용부터 가능. 별도 설치나 외부 평가 API 없이 UDRP 내부 연구 결과에 우선 적용. Evidence Ledger의 파일 해시·정확 발췌·ID 검사 원리 및 ALCE/NLI, 연구 논문의 attribution 의미 검증 설계를 부분적으로 참고하되 평가기 설치/활용 확정은 별도 필요.

## 5. 관측·종료·다음 단계
- 실제 외부 발견 질의 7(저장소 3 + 웹 4), repository 내부 code locator 3, 합10. 외부 직접 조회 요청 15(웹 open3 + find3, 파일6 + 과거 pin 재조회3; find 1 no-match, 접근 실패 없음). 프로젝트 자체 원문 6회 별도, 원문 성공. 검색 결과 상위15 반환 및 일부 관련 후보 실사에 집중. 실제 사용자 문서 전달·코드 설치/실행·유료 API 호출 없음. 프로젝트 기록만 갱신.
- 다른 접근: 정확한 기능명뿐 아니라 라이선스/해시·출처 검증·citation parsing·claim entailment 별도 탐색을 통해 낮은 스타의 직접 유용 후보까지 발견. 관련 완성형 평가기·부분 모듈 비교를 통해 현재 요구에 적합한 **기존 조회 기능+검사 설계 재사용** 결정. 새로운 전용 플랫폼 개발 보류.
- 종료: 검토 목적에 충분한 직접 근거 및 제한 사례 확인. 더 많은 평가 프로젝트 탐색을 기계적으로 반복하지 않음. 전체 독립 주장 검증 감도·정확도, 다른 도메인/모델·독립 L2 대조, 소비 토큰/시간, 권리 적합성·외부 도구 실제 실행 결과 미확인.
- 다음 실제 연구/검증에 이 카드를 자연스럽게 사용하고, 카드로 중대한 누락을 놓치는 경우(완전성)까지 별도 확인. DGC와 Evidence Card는 기존 프로토콜에서 지시하는 품질 행동의 실행 후보, 정식 프로토콜이나 평가 점수는 동결. 사용자에게 추가 대규모 비교 실험을 요구하지 않으며, 새 프로토콜 후보의 독립 효과 검증은 필요시 선택적 사전 동결 L2/L3 및 원래 holdout·다모델·출시 게이트로 수행.
