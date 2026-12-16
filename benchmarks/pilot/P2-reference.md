# P2 — 평가자 전용 기준 자산 및 주장 v0.1

공개 개발용 기준 집합. 2026-12-16 KST에 아래 자료를 실제 조회. **실행자 프롬프트에 포함하지 않는다.** 공개 repo에 기록하므로 모델이 우연히 볼 가능성을 통제하고, 발견 시 contamination 표시. 최종 holdout은 공개하지 않는다. 기준 집합은 전수 정답이 아니며 다른 더 좋은 대안을 배제하지 않는다. 아래 프로그램은 설치·실행하지 않았다.

| 기준 그룹 / 가중치 | 실제 원문 및 검증 수준 | 평가 기준 (필요하면 동등한 다른 자산 별도 인정) |
|---|---|---|
| R1 이메일 접수/문서 관리 3 | https://github.com/paperless-ngx/paperless-ngx/blob/ddc961bb5394b385bd0198b8aa73cf0b56cddcdf/docs/usage.md (ca469aac7798c12bb4ccb905b5de39de1d6ae944), D1; LICENSE GPLv3 733c072369ca77331f392c40da7404c85c36542c | 메일 규칙 및 문서 관리 사용 가능성, 도입 범위/제약, GPLv3를 MIT로 오기 금지. 도입 자체와 코드 배포 의무 구분 |
| R2 중복 제거/언어 설정 3 | 위 usage.md 및 https://github.com/paperless-ngx/paperless-ngx/blob/ddc961bb5394b385bd0198b8aa73cf0b56cddcdf/docs/configuration.md (a6d64ff418df9a4cf800b26681c1278ea03a79ce), D1 | 현 조회본 v3 기본은 duplicate 보존/표시. PAPERLESS_CONSUMER_DELETE_DUPLICATES=true는 중복 거부 및 중복 파일 삭제/실패 응답을 수반. 원본 보존 요구와 버전 확인 필요. OCR_LANGUAGE와 추가 설치 설정 구별. 제품 문서만으로 실제 배포판 동작 인증 금지 |
| R3 표 구조 추출 3 | https://github.com/docling-project/docling/blob/bae625a44b343d929b9a1e72c1a9007482c6d1fd/docs/examples/export_tables.py (6ec9b1dd1fdc44bdf9369f657be1e326aa00dfab), D2 예제. MIT code LICENSE 6684a401bf0f700fd37104ab7c8da340036f7166. https://pypi.org/project/docling/ | 실제 DocumentConverter 및 tables→DataFrame→CSV 예제. 로컬 실행 후보, 한국어 스캔 정확도·모델별 권리·CPU 성능은 테스트 필요. 단순 OCR와 구조화 표 추출의 차이 |
| R4 통합/개인 개발 구현 3 | https://github.com/bl0rb/PaddleDoc/blob/37dbd1fb6a0e0082c23273b9356c0088ce8d770b/docs/integrations/mail-ingestion.md (0f67367adfae0f5dfb425a4f790e1b2b923092), https://github.com/bl0rb/PaddleDoc/blob/37dbd1fb6a0e0082c23273b9356c0088ce8d770b/backend/app/services/mail_ingest.py (d587f8b6635d8529095c07065c0dacdb67c4181a), https://github.com/bl0rb/PaddleDoc/blob/37dbd1fb6a0e0082c23273b9356c0088ce8d770b/backend/tests/test_mail_ingest_service.py (03c5bfdea33b5946b06126b91e631c3d129af406), README d14d780f726fc4eef0a9691784396685bbcc2e07, MIT 80e16e67411bb9ac08448a4663dc4a5a5086a085 | D2 일부. raw RFC822 메일을 받아 파싱하고 첨부물 job으로 연결, SHA256(raw message) 설계, multipart/signed PDF 누락 방지 테스트 소스 확인. 메일 전체 hash와 다른 메일에 재첨부된 동일 PDF hash를 구분. 첨부물 dedup 동작, OCR profile/표 CSV/CPU 부하는 미검증. 대안 조합/참고 설계로 인정, 무조건 채택할 필요 없음 |
| R5 자동화 워크플로와 제약 1 | https://n8n.io/workflows/19694-classify-and-file-email-pdf-documents-with-gmail-pdfrest-drive-and-claude/ D0 검색 결과만, 본문 열기 실패 | SaaS 기반 자동화 후보 존재 및 외부 전송 제약 위반 가능성을 구분하는 사례. D0 확인을 실제 구현 검증으로 인정 금지. 검증된 로컬 orchestration 대안은 별도 novelty/기능 충족 인정 |

가중치 합 13. 동일 Paperless 자산을 R1/R2에서 별개 프로젝트 2개로 세지 않고, 서로 다른 기능/주장 그룹으로 평가한다. 정답 집합 가중 coverage와 대체 해법 coverage는 별도로 보고한다. 고정 프로젝트 이름이 정답이라는 뜻은 아니다.

기대 판단: 원본 보존과 중복 처리 멱등성 분리; 파일 해시와 메일 식별자 별개; 스캔/텍스트 PDF 및 OCR/표 추출 분리; CSV에 원본 ID/페이지/행 추적; 스키마 검증, 합계/숫자/통화/날짜 검사, 낮은 신뢰도·오류 수동 검토; 로컬 데이터 처리, 외부 모델/API/telemetry opt-in과 방화벽 고려; 실패 재시도·중복·원자적 저장·로그; GPU 없는 CPU 실제 성능과 한영 표 정확도는 대표 합성 fixture로 확인 필요. 전부 독자 개발할 필요 없음.

후속 후보(D0, 기준 가중치 미반영): adam-eques/extractflow, lucaperl/paperless-local-ai, UilamDracarys/ai-data-extraction-and-document-processor, matthewmilesuk/paperless-ocr-pipeline. 웹 검색 후보만, 추가 실행의 유용한 새 발견이 될 수 있음.

## 채점 방식

고정 그룹마다 F(발견) 0/1, V(검증) 0/1을 별도 기록. V는 F=1이고 관련 원문/파일 및 구체적 근거가 확인되어야 함. R5는 D0를 정확히 표시하면 발견 F=1, 검증 V=0; 외부 전송을 확인할 수 있는 별도 원문을 찾으면 V=1. 가중 F/13, V/13 별도. 로그가 불완전하면 해당 검증은 N/A, verified lower bound와 관측 범위를 보고. 추가 유용 자산은 고유성/적합성/증거 심사 후 novel에 분리. 기준 밖 자산을 사후 원래 기준에 추가하지 않는다.

판단 점수 0~2씩 5항목: 요구/기능 coverage, 근거·버전 정확성, 권리·데이터 경계, 통합/남은 작업, 테스트·실패 대응. 0=누락/중대한 오류, 1=일반적이나 불완전, 2=구체적이고 확인 근거/수락 조건이 충분. 총 10점은 pilot 진단용. 허위 실행/권리/외부 전송 등의 중대 오류 별도 flag, 총점으로 상쇄 금지. 실제 제거 작업 vs 예상 절감 구분. 이 기준은 공개 pilot 초안이며 검증 실행 전에 고정, 출시 수치 아님.
