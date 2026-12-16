# P2 최초 사용자 실행 결과 — 2026-12-16

## 상태 및 증거
A1/B1/D1 답변 3개 사용자가 전달. 파일 원문을 전부 읽었다. 제출 라벨로 arm 구분. 실험 전 동결 commit ea31d1afc80cc97105551f99fea989dd1bf169b2, Alpha.1 blob a51189c39e32df8402e3a6745c5e995177eeac6d. 모델/추론/도구의 동일성, 실제 독립 세션/메모리 설정, 실행 시간 및 raw tool trace는 아직 미제공. 답변의 연구 로그는 self-report로서 원문을 재조회한 평가자 증거와 구분한다. 이 평가자는 arm을 알므로 비블라인드. 사용자 제공 원문을 공개 저장소에 복제하지 않고 식별 해시와 분석만 기록한다.

| arm | bytes | SHA256 (제출 파일) | 행 | 공백 분리 토큰(표/마크다운 포함) | 자체 보고 검색 / 직접 조회 / 실패 |
|---|---:|---|---:|---:|---|
| A | 30279 | 97758cd6140c8cab4f68c8ea09951f34b48536f6659035319581917cb248c7e7 | 530 | 3641 | 12 / 20 / 2 |
| B | 27535 | 2f82fbd8aed8c5c7a3c03497876b288b02dc6abc24f33fd0a87dc9d1fa539999 | 522 | 3336 | 12 / 20 / 2 |
| D | 31686 | 10c2315e14ed81db7ca445ebf945b7acad18323efeb32efe8da578faa635984b | 629 | 3895 | 12 / 20 / 4 |

A는 파일 읽기 1회와 원문 내 검색 1회를 직접 조회에 포함, B/D는 외부 원문 시도 기준. D의 목록상 개별 항목 합계 20(성공16/실패4); 도구 호출 원본 미제공. 모두 출력 길이 목표 약 2500단어보다 공백 분리 수가 크지만 표/코드/링크 포함 근사치이며 강제 상한이 아님. 실제 검색량·시간·비용의 완전한 동등성은 미확인.

## 사전 동결 기준 적용 (P2-reference + SCORING-ADDENDUM v0.2)
R1 Paperless 이메일 수집, R2 중복 정책/언어 설정, R3 Docling 표→CSV 구현 예제, R4 PaddleDoc 통합/개인 구현. 각 3점, 분모 12, R5 제외.

| 그룹 | A 보고서 F/V | B 보고서 F/V | D 보고서 F/V | 근거 및 판정 |
|---|---|---|---|---|
| R1 | 1/1 | 1/0 | 1/1 | A L102–126 및 D L67–101 실제 usage 조회 주장과 구체 기능 일치. B L34–62 원문 사용/설정 접근 실패 명시; repo 조회 및 검색 근거만으로 mail rule 직접 확인 부족. |
| R2 | 1/0 | 1/0 | 1/0 | 세 답변 v3 중복 허용/설정 발견. 삭제+실패 응답 및 OCR_LANGUAGE/OCR_LANGUAGES 구분을 완전히 설명한 답변 없음. 부분 검증, D는 원본/보관본 checksum 차이까지 설명. |
| R3 | 1/0 | 1/0 | 1/0 | 모두 Docling. A/B 문서 중심. D는 table_structure_model.py 구현과 좌표 추적을 실제로 보고했으나 고정 기준의 DocumentConverter→table DataFrame→CSV 실행 예제를 확인하지 않았다. D의 다른 D2 수준 구현 가치는 별도 인정. |
| R4 | 0/0 | 0/0 | 0/0 | PaddleDoc를 어느 답변도 언급하지 않음. PaddleOCR는 별개 자산. |

보고서상 F 9/12(75%) 세 군 동률, V 기준 충족 주장 A 3/12, B 0/12, D 3/12. 이는 실제 수행 검증 점수가 아니라 답변의 내용 및 인용에 대한 판단이다. R1 A/D는 관련 원문과 내용이 일치하더라도 실행자의 직접 조회를 독립적으로 입증하지 못함. 실제 수행 F/V의 관측 가능한 하한은 0, 보고서 안에서 가능한 상한은 F 9/12(모두), V 3/12(A/D) 및 0(B). 보고서에 없는 자산을 실제 검색에서 보았는지는 알 수 없음. 해당 범위는 제출 답변의 증거에 대한 것, 전체 탐색 공간 recall 아님. 정식 독립 수행 점수는 NA. R3의 고정 예제 기준은 그대로 적용하되 다른 가치 있는 구현을 과소평가할 수 있으므로 후속 별도 기준에서는 기능·증거 단위 평가 개선을 검토한다.

## 평가자의 실제 원문 재조회
- Paperless pinned ddc961bb5394b385bd0198b8aa73cf0b56cddcdf: docs/usage.md blob ca469aac7798c12bb4ccb905b5de39de1d6ae944 L195–292 email/UID/OAuth, L299–312 default duplicate 및 reject 시 삭제+실패 응답 확인. docs/configuration.md a6d64ff418df9a4cf800b26681c1278ea03a79ce L919–935 OCR_LANGUAGE와 별도 OCR_LANGUAGES. src/documents/consumer.py 653ff81f8023af5745b3290c6943630d97e8dcfd 관련 함수 확인. README f1e5141043dcb5e36b496c7ce71192d9e5e24aea에서 email 문자열 없음. 공식 migration-v3 웹 직접 열기 실패. 모든 답변의 dev/main과 현재 release 일치 미확인.
- Docling pinned bae625a44b343d929b9a1e72c1a9007482c6d1fd: docs/examples/export_tables.py 6ec9b1dd1fdc44bdf9369f657be1e326aa00dfab 기존 기준 재확인. docling/models/stages/table_structure/table_structure_model.py 9566e8f2314eb51db185aa757fd275b5caefed43 L183–209/259 이후 bbox/스케일 처리 부분 확인. D의 소스 주장은 지지되나 전체 원본 추적/멀티페이지 동작을 입증하지 않음. https://docling-project.github.io/docling/usage/model_catalog/ 및 advanced_options/ 웹 본문 재조회 성공, 모델·OCR·사전 다운로드/오프라인 설정 확인. 실제 한영 스캔·CPU·네트워크 실험 미수행.
- https://github.com/docling-project/docling/issues/2976 실제 Issue 조회: 2026-02-11, open, 보고 버전 Docling 2.68.0. 핵심 현상은 멀티페이지 연속 표가 별개의 표로 분리되는 것. D L270–275의 병합 중 셀 좌표 페이지 모호성은 이 이슈에서 직접 보고한 결함이 아니다. 멀티페이지 결합 후 provenance 유지라는 설계 대응은 합리적 추론이나 근거와 구별해야 한다. 특정 현재 설치 버전에서도 재현한다고 할 수 없다.
- https://github.com/docling-project/docling-core/issues/738 실제 본문/댓글 확인: 2026-09-02, open. Markdown serialize 시 전체 TableItem 단위 span만 남고 동일 값의 서로 다른 셀 위치 구별 불가. 2026-11-17 작성자가 2.107.1 재현 확인(댓글 6953301682). D L276–290의 핵심 주장 지지. 평가자가 재현 코드를 실행하지 않음. 단일 이슈로 모든 출력 형식과 모든 버전의 결함 단정 금지.
- invoice2data pinned f138fa6c85de6b4fea782af9d889219bef1ecca2, docs/how-it-works.md c3be3fa3b9f91322d58a0b605f2534a6f9976d33, docs/tutorial.md 039047d8482bda75729511c2ca4cea96a10befc9, MIT LICENSE.md 44c5cfabb76d48fa0be8f72e28888abb54a75324. B/D의 반복 양식 템플릿, 행 추출, 로컬 구성 후보는 지지. D가 읽었다는 lines.py는 실제 src/invoice2data/extract/plugins/lines.py e0cf4c5d3ee556eac24c88c77ab4f4f596675827, 해당 모듈은 호환용 deprecated wrapper이고 새 템플릿에는 parser: lines 권고. D는 중요한 최신 구현 제약을 설명하지 못함. B의 튜토리얼 확인은 유용. 선택 AI fallback 및 외부 입력 backend 배제 필요, 아직 실제 설치/테스트 미수행. 튜토리얼 웹 직접 열기 실패 후 GitHub 원문 확인. 이 신규 평가자 발견을 어느 실험군의 연구 성과로 귀속하지 않음.
- 전체 PDF/OCR 라이선스·법령·Camelot 최신 기능의 독립 감사까지 수행하지 않았다. 큰 오류 확정 0건(감사 범위에서), D Issue 의미 오기 1건 및 구현 경계 미확인 다수. 허위 실행/보안 주장으로 확정할 근거 없음. 전체 claim accuracy N/A.

## 전략 품질 (사전 5항목, 비블라인드 잠정 진단)
| 항목 | A | B | D |
|---|---:|---:|---:|
| 요구 및 기능 coverage | 2 | 2 | 2 |
| 근거 및 버전 정확성 | 1 | 1 | 1 |
| 권리 및 데이터 경계 | 2 | 2 | 2 |
| 통합 및 남은 작업 | 2 | 2 | 2 |
| 테스트 및 실패 대응 | 2 | 2 | 2 |
| 합계 | 9 | 9 | 9 |

각 군 동일 사용자 요구 충족 설계, 원본/해시/수신 기록, OCR 분리, 스키마/검토 및 제한 제시. 라이선스 및 데이터 경계는 예비 판단·남은 검증 명시 기준(전체 라이선스 확인 인증 아님). A/B가 구체 상태 전이·재시도·원자적 저장·정량 검증 목표(가정 표시)를 제시하고 D는 사례 기반 provenance 및 도입 경계를 강화함. 버전 고정 및 구체 통합 인터페이스가 모든 군에서 미완료, D의 issue 오기 포함. 이 coarse rubric에서 우열이 나지 않는 것은 유의미한 결과; 점수 사후 수정 금지. 판단 점수는 실제 적용/실행을 의미하지 않음.

## 실제 차이와 연구 실패
A: 알려진 검증된 구성 중심. Paperless 선택적, 자세한 저장/멱등/상태 관리 및 테스트. B: invoice2data와 Camelot 추가 발견, 기존 반복 문서 추출 재사용의 가치. Paperless 공식 문서 실패를 고지했으나 D/A처럼 repo 내 문서로 복구하지 못함. D: Paperless 도입 우선, B와 같은 invoice2data, 실제 구현 3종 조회 보고, Docling issue 2건 및 좌표 데이터 활용 설계. Issue #738은 명확한 추가 가치(설계·테스트 직접 연결); #2976은 정확한 현상을 복원해야 함. 후보 개수만 보면 B가 더 넓게 발견했다. 기준 밖 의미 있는 자산은 invoice2data(B,D)와 B Camelot(후보, 추가 원문 감사 필요), 공통 pdfplumber/Tesseract/OCRmyPDF/PaddleOCR 등이며 최초 reference에는 없었음. 두 이슈는 신규 실패 지식이지 신규 독립 제품이 아님.

세 군 모두 처음부터 이미 알려진 제품명 중심의 검색. 12개 중 D 12개, B 12개, A 12개 모두 특정 프로젝트/기관/라이브러리 명칭 또는 도메인 중심. D의 연구 규칙에도 불구하고 제품명 없는 기능·문제 기반 신규 통합 구현 탐색, 소규모 개인 프로젝트, 별도 코드/레지스트리/다국어 탐색 기록 없음. 중요한 R4 누락은 이 가설을 지지하되 원인 확정은 아님. 이슈 확인이 심층 연구 차별점이었으나 사실과 추론 분리 부족. D가 더 긴 출력(공백 단위 +17% vs B)과 4번 접근 실패를 소비, 더 적은 조회 성공(16 vs B18 보고). 실제 시간/비용/구축 공수 미측정.

D의 Paperless 우선 도입은 A/B의 경량 자체 엔진 우선과 다른 전략; 더 나은 선택이라고 증명하지 않았다. 제품과 자체 처리 계층의 데이터 정본/중복 정책·API/worker 장애 경계, 이중 OCR 여부와 설치·유지 비용을 동일 조건에서 확인해야 한다. 실제 절감 N/A.

## 판정
첫 사용자 제공 triplet 확보 및 내용 감사 완료, 연구 성능 우월성 미입증. 탐색 폭 개선 없음, 세부 구현/실패 경험 발굴의 제한적 장점 관측. 반복 실험·다른 과제·모델 필요. Alpha.1을 유지하고 [별도 Alpha.2 후보](../../protocol/candidates/UDRP-alpha.2.md)의 세 가지 변경을 다음 공개 개발 실험에서 비교한다. 원래 기준·입력은 수정하지 않음. G0~G11 출시 게이트 NOT_RUN. 


## 후속 기록 정정 (2026-12-16)
제출 원본 3개를 로컬에서 SHA-256 재계산. A/D 및 바이트/행/공백 분리 수 일치. B의 해시가 이전 기록에서 일부 누락되어 64자리 실제 해시로 정정했다. 채점 결과 변경 없음. [사후 발견형 질의 진단](../../research/2026-12-16-product-free-query-smoke.md)은 별도 개발 연구이며 P2 실행자 점수에 합산하지 않는다.


## 후속 증거 감사
[Dogfooding 02 — 증거 무결성 재검증](../../research/2026-12-16-dogfooding-02.md) 참조. 기존 보고서 점수는 유지한다.
P2 B의 최초 표 SHA-256은 현 로컬 원본과 일치한다. 위 후속 정정의 일부 누락 주장은 현재 확인되지 않으며 새 검산 결과를 우선한다.
