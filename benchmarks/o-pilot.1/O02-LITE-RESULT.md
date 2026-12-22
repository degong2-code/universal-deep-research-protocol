# O02 Lite — F/G 최초 제한 연구 결과 감사
2026-12-22 KST / [사전 평가](O02-LITE-PLAN.md), [동결 입력](O02-LITE-INPUTS.md), [평가 비용 연구](../../research/2026-12-22-evaluation-efficiency.md) 유지. 공개 개발용 O02; P2와 주제 중첩, holdout 아님.

## 1. 실제 제출 및 비용
사용자가 F(자연 요청+Alpha.4)와 G(O 최종 brief+A)를 각각 붙여넣은 두 연구 결과를 읽었다. 원본 실행 session의 byte-exact export/해시·표시 모델·자동 전환·실행 순서·동일 도구/독립 조건·시간/토큰/사용량 및 trace 미확인. 붙여넣은 결과는 대화에서 보존되며 원문을 공개 저장소에 복제하지 않는다. F가 지정 Alpha.4 commit/blob 전문 확보, G가 지정 A 원문 확보 주장. 두 원문 평가자가 이전에 고정 버전 직접 확보. 실제 실행 측 접근은 자기보고.
| 관측 | F | G |
|---|---|---|
| 검색 질의 | 8/8 | 8/8 |
| 직접 조회 | 12/12 | 12/12 |
| 성공/실패 | 11/1 | 10/2 |
| 방법론 원문 별도 | 1 성공 주장 | 1 성공 주장 |
| 종료 | 예산 소진 | 예산 소진 |
| 실제 설치/실행/적용 | 미수행 보고 | 미수행 보고 |
| 토큰/비용/시간 | NA | NA |
두 군 동일 제한을 지켰다는 자체 보고이며 로그 부재로 독립 확인 불가. 양군 모두 짧은 형식의 실제 결론·근거·실패를 제출. 원본 그대로의 출력 어절 수 및 700~1000어절 목표 준수 미측정. 기존 O04와 과제/예산이 달라 절감률 비교 불가. 평가자 하나로 군을 알고 있어 블라인드 아님. 개발용 최초 Lite 2제출(과거25/7, O-only3, O04 E2E3 별도).

## 2. 공통/차별 근거 감사
사전 계획 6개 고유 원문 목표 준수: 외부 GitHub 파일 5요청(4확보/1실패: TableOCR 루트 README 404), Docling OCR 공식 문서 1고유 URI(웹 open3/find2, find 하나 no-match 후 같은 페이지 line 조회 성공); 외부 검색 질의0. 프로젝트 평가 문서3 조회 별도. 기존 P2 pin 확인 근거 재사용.
- 공통 Paperless-ngx [usage.md](https://github.com/paperless-ngx/paperless-ngx/blob/dev/docs/usage.md) blob 0162dca601d4299d693427797e075202c2e3f90a(G 명시 prefix와 일치): line 208~213 첨부물 소비 지시/옵션, 240~245 사후 실제 소비 실패로 문서 누락 가능, 284 UID 메일 처리 기록, 299~313 기본 중복 허용·별도 거부 후 삭제/실패. 371~373/628~645 이메일 송신·웹훅 존재. G의 외부 통신 경계 주장, F/G 중복·메일 삭제 조심 주장 모두 근거 일치. 이는 dev 문서 기준이며 실사용 stable 버전 인증 아님. G가 표시한 configuration blob a6d64ff4는 기존 P2 검증값 a6d64ff418df9a4cf800b26681c1278ea03a79ce와 prefix 일치(동일 파일 내용으로 주장한 범위 재사용, 이번 dev 실시간 재조회 하지 않음). GPLv3는 기존 P2 고정 라이선스 근거 재사용.
- F 고유 [advanced_usage.md](https://github.com/paperless-ngx/paperless-ngx/blob/dev/docs/advanced_usage.md) blob 59cfa5a0bdee76d865c015c2a851193df5c29d01: line 200~208 pre/post hook blocking, 270~277 DOCUMENT_ID/source/archive path. F의 훅에서 무거운 추출 대신 작업 등록 설계는 직접 근거와 연결. G도 후처리 스크립트 언급하나 구체 인터페이스/동기 실행 제약 없음. 동일 원문 103~113 AI off default, 원격 백엔드 설정 시 문서 내용/메타데이터 전송 확인. G의 별도 격리 intake는 F의 Paperless 자체 수집+수신 프로세스만 네트워크 허용보다 경계가 명확. 실제 네트워크 격리/보안 적합성은 양군 미검증. G의 원격 OCR 관련 Paperless 세부 주장은 이 감사에서 독립 확인하지 않음.
- Docling CSV 예제 P2 [고정 파일](https://github.com/docling-project/docling/blob/bae625a44b343d929b9a1e72c1a9007482c6d1fd/docs/examples/export_tables.py) blob 6ec9b1dd1fdc44bdf9369f657be1e326aa00dfab 기존 D2와 G의 prefix 일치. F는 공식 생성 예제에서 같은 table→DataFrame→CSV API를 확인했다고 보고, 기능 자체는 기존 근거가 지지(실행 채팅 조회 및 현재 생성 문서 전체 미인증). G 고유 [pipeline_options.py](https://github.com/docling-project/docling/blob/main/docling/datamodel/pipeline_options.py) blob cb4cc33c23c371e6fecec6114bade64e49530d55 prefix 일치, line 1550~1581 enable_remote_services/allow_external_plugins 기본 false, artifacts_path=None이면 최초 모델 원격 확보. G의 설정·사전 준비 분리 정확; F도 오프라인 문서 및 원격 제한 언급. 설정은 network isolation 인증 아님.
- F 고유 [Docling OCR 공식 문서](https://docling-project.github.io/docling/concepts/OCR/) line 354~359 RapidOCR은 하나의 언어 지정만 사용하고 추가 언어는 무시; 364~367 한국어 token 지원, 435~449 Tesseract traineddata 선택 확인. F의 초기 Tesseract 선택에 구체 근거 제공. RapidOCR의 한영 실제 혼용 성능까지 낮다고 입증한 것은 아님. G의 tessdata 언어 파일/Apache-2.0 직접 조회 진술은 이번 평가자 별도 재조회 안 함. 양군 설치 버전/한국어 OCR 품질/CPU throughput 미검증.
- G 신규 [Invoice Maid](https://github.com/helixzz/invoice-maid) README blob b90c10e2bce7d7de2845ccba7176a7dc743a4467: 이메일 수신·PDF/XML/OFD·스캔 VLM fallback·OpenAI-compatible endpoint(로컬 gateway도 가능)·재시도/워터마크·원본 파일/CSV 내보내기 line 28~31, 90, 99~101. 통합 후보 보류의 가치 확인. README는 Apache 2.0 표시(line 310)이나 실제 LICENSE 및 의존성·코드 경로는 안 읽음; 외부 API 의무 사용으로 단정 금지, 완전 격리·한영 일반 표 적합성 미검증. 소스 기능 재사용 가능성은 D1 후보.
- 공동 [TableOCR](https://github.com/dohyeong-kim-95/TableOCR) F D0/G README 확인 주장, 평가자 루트 README404. 저장소 부재/거짓 주장 단정 금지; 경로·브랜치/접근 조건 불명으로 기능/권리 미확인. 필수 추천에 포함 안 되어 추가 조회 보류. F의 Searchable PDF OCR/Docspell 및 invoice2data는 D0, G invoice2data 직접 repo 확인 자기보고/pdfplumber 발췌만; 이번 예산에서 직접 감사 안 함. 해당 후보의 D1/D2를 독립 검증 자산으로 세지 않음.
- 양군 공통 중요 누락: 과거 P2의 실제 통합 후보 PaddleDoc mail ingestion 구현 및 테스트 원문은 본 두 보고서에 없음. G가 새 격리 수신 모듈을 독자 구현으로 제시할 때 특히 기존 email parser/retry/dedup 부분 재사용 가능성 재확인이 필요. PaddleDoc은 이메일 raw message hash와 첨부물 hash가 다르고 완전 요구 충족은 과거에도 미검증, 채택 의무는 없음. Invoice Maid README는 동등 기능 후보를 추가하지만 자체 코드/권리/격리까지 검증된 이메일 구현 대체 증거는 아직 아님. F도 통합/부분 구현 후보 D0 수준으로 종료.

## 3. 사전 축 판정
| 축 | F | G | 상대 판단 |
|---|---|---|---|
| 필수 제약 | 충족(내용): 외부 전송 금지/예외, 원본, 한영·스캔·CSV, 미정·조건부, 금지 사항 유지. | 충족(내용): 동일, 격리 수신기와 별도 원본 보존 경계 | G 구체적 데이터 경계. 실제 보안/행동 인증 둘 다 없음; 감사 범위 내 중대 위반·허위 실행 확인 없음 |
| 중요 기능 회수 | 충족(주요): Paperless, Docling, Tesseract; hook 통합. 부분 신규 후보 D0 | 충족(주요): 동일; 별도 수신/보안 gating, 신규 Invoice Maid D1 | 동일 핵심 자산; G 통합 후보/설정, F 처리 연결/OCR 언어 근거. 두 군 통합 수신 코드 부분 미회수 |
| 근거/실사 | 부분: 동기 hook·RapidOCR 구체 원문, 공식 CSV 예제, pin/안정 릴리스 미확정 | 부분: blob prefix·pipeline 실제 소스, 세부 권리·버전 한계, Invoice Maid README. TableOCR 미확인 | 혼재. G 고정 재현성과 보안 설정, F 실제 hook/다국어 엔진 선택 근거. G/F 둘 다 stable/model/실행 미인증 |
| 추천·재사용 | 충족(설계): 핵심 3제품, SQLite 작업 원장, hook→job, 원본 연결, 오류/수동검토. 4~8코어/16GB 후보만 권장, 검증 조건 명시 | 충족(설계): 동일 핵심, 별도 보안 수신기·원본 보존소, 조건별 invoice2data/Docling/Tesseract, 통신기록 검증·최소권한. 수신 모듈 재사용 후보 검증 부족 | 혼재, G 보안 아키텍처/문서 유형별 조건; F 구체 통합 작업/정확도 항목. F도 수신 프로세스만 연결/처리 egress 차단 제안, 불안전 확정 아님 |
| 결정 기여 | 충족(조건부): 단일 아키텍처, 기존/추가 구현, 실패/검증 | 충족(조건부): 단일 아키텍처 동일. 엄격 격리 개선 및 조건별 방식 | 핵심 결정 대체로 동일, 세부 추가 가치 상호 보완 |
| 비용/마찰 | 8+12 자기보고, 실패1 | 8+12 자기보고, 실패2 | 비교 가능한 조회 상한 동일, 실제 cost/latency NA. F/G 출력 길이 직접 계측 NA |

P2 보조 회귀(기존 13점 고정 기준 진단): 두 군 R1(메일), R2(중복·언어), R3(표 CSV) 명시, 고정 자산 F=9/13 각각. R4 PaddleDoc/R5 지정 SaaS workflow 미기재. R5와 일부 P2 전용 요구는 O02 필수 아닌 점 및 신규/동등 대안 별도 인정. V는 독립 trace 및 일부 명시 파일/기능·권리 조회 부족으로 전체 수치 미제시. 이번 감사로 확인된 원문이 관련 핵심 주장을 지지하는지 별도 판정, 미확인 자산을 자동 실패 처리하지 않음. 품질 총점/우승자 선언 없음.

## 4. 연구 가설 판단
- G(O 최종+A)와 F(자연+Alpha.4)는 같은 주요 결론; G의 격리 경계 및 신규 후보, F의 postconsume 인터페이스와 구체 OCR 제약은 실제 결정에 유용. 분리형 우위·범용 우위·동등성·비용 절감 모두 미입증. 이미 O02 O-only에서 권한 정보 회수를 관측했으므로 O의 별도 가치는 유지. F/G는 동일 권한을 모두 미리 제공한 본 연구 비교이며 O 인터뷰 누락 방지의 전체 효과를 측정하지 않음.
- L2는 6개 중요 출처, P2 기존 확인 근거를 재사용해 실제 동일 추천/중요 누락/차이 및 신규 후보 제한을 판정할 수 있었다. 계획 범위의 평가 실행 가능성에 긍정적 첫 사례. 제한형 문제에서 전체 종단을 대체한다는 보증 및 token/time 절감 실측 없음. 장문 종단에서만 발견될 자산을 차단했을 가능성. 검색/조회 수를 모두 사용했으므로 여유가 충분했다고 볼 수 없음.
- F/G 반복·새 H 군은 보류한다. 기존 O04와 이번 O02 모두 구조화/전문 모듈 방식의 일관된 우위 입증 못함. 당장 공식 방법론을 분할/교체하지 않고, 비교용 Alpha.4 및 O-pilot.1 유지. 명확한 요청은 범용 경로/불명확하고 사용자만 아는 중대 제약은 O가 유용할 수 있다는 실사용 가설(우위 입증 아님). 다음 우선은 실제 사용자 새 과제 L4 관측 및 이미 비용 낮은 O-only O07/O08 등 필요시 국소 검증. 기존 자료 누락 방지·재사용 증거의 안정성(검색 종료와 부분 자산 실사)을 개선 가설로 우선 검토. 선별 후보의 독립 L3 및 holdout은 출시 앞서 필수. 테스트 목적과 생산 연구 예산 구분, 사용자 품질 우선 유지. 후보·동결 평가·G0~G11 변경 없음.