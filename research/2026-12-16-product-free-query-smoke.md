# P2 발견형 질의 진단 (비독립, 사후 기전 검증)

P2 A/B/D1 응답을 확인한 개발 채팅에서 제품명 없는 기능 중심 검색의 실현 가능성을 검증하기 위해 새 웹 질의 3개를 실행했다. 과제와 기준 자산을 알고 있으므로 독립 A/B/D 실험이 아니며 Alpha.2 자체 실행 결과도 아니다. 기존 12개 질의와 같은 검색 엔진/시간/정렬의 대조 실험 아님.

실제 질의:
1. site:github.com self hosted email PDF attachment OCR document processing pipeline deduplication
2. site:github.com local invoice extraction IMAP PDF OCR CSV pipeline
3. site:github.com document ingestion email attachment hash OCR table extraction self hosted

검색 결과에서 기존 P2 R4 https://github.com/bl0rb/PaddleDoc 를 다시 발견. 추가 후보 https://github.com/ljutaev/local-invoice-ocr , https://github.com/doc-bricks/UniversalInvoiceMail , https://github.com/stathis95/invoice-pipeline , https://github.com/northkeellabs/invoice-intake-agent , https://github.com/lektohq/lekto , https://github.com/Bitpainter75/mail-pdf-bridge 등 확인. 세 군 답변에 없던 자산들. D0 후보를 바로 적합성/재사용으로 인정하지 않는다. 전체 검색 결과 전수 평가 아님.

## 실제 원문 확인
- ljutaev/local-invoice-ocr commit a1c3c2cc3ad323ae70687175904798fb2ddbf861 (2026-06-08), tree untruncated, 루트 LICENSE 확인되지 않음. README 0e59d07159a371807df842939a9978270a7abe32에 IMAP, local LLM, 검토 UI, CSV/JSON, 암호화 원본, 자체 테스트 38개 통과 주장. 실제 코드 invoiceflow/ingest.py 7cea887710f0b5218d3098552c3fc6364453f7a2에서 원본 SHA-256 조회, 동일 해시 skip, 암호화 파일 쓰기 및 job 생성 확인. tests/test_ingest.py 8033ae53bf1583f79a02f2da165c9650538f7043에서 원본 복호화 동일성 및 반복 입력 중복 테스트. tests/test_email_source.py 7266261953f780a709b656d303af38808e04c1aa에서 메일 첨부 형식 필터·job 생성 테스트. invoiceflow/config.py 6683633ed88f7b62b12049db6db544cfedd61e31: OCR 기본 eng, OLLAMA_URL 환경변수 변경 가능, 기본 모델 qwen2.5:14b. README의 macOS/Keychain 및 Apple Silicon 권장, GPU 없는 일반 PC 성능/한국어/외부 통신 차단 미검증. 단일 사전 조회+저장만으로 동시성/원자성·모든 메일 수신 이력 보존 확정 불가. 실제 테스트 실행 없음. D2 부분 확인, 직접 코드 재사용 권리 미확정, 설계 참조 후보. 기존 과제와 기능 중첩도가 높다는 사실과 실제 적합성은 별개.
- stathis95/invoice-pipeline commit 63343205b8ebf36d21fa17112d6e813253b99f56 (2026-06-27), tree untruncated, 루트 LICENSE 확인되지 않음. README 76cd76cd47ad1c3a9d6431d35df286539fc4ef4c D1. IMAP+외부 포털/브라우저 다운로드, PDF fallback, 공급자별 식별 및 오류 분리. 외부 포털 접근·권리·CSV/원본 추적 미확인; 전체 채택 금지.
- doc-bricks/UniversalInvoiceMail 검색 결과 D0, GitHub commit 조회 실패. 다른 후보 D0.

## 판단
3개 발견형 질의에서 이전 P2 답변에 없던 기존 프로젝트 및 R4가 실제 검색에 노출되었다. 적어도 이 시점의 이 검색 도구에서 검색 경로 전환이 유의미한 추가 후보를 얻을 수 있음을 확인했다. 기존 12개 제품명 중심 질의와 통제 비교하지 않았고, 해당 프로젝트를 직접 설치하거나 검증한 것이 아니므로 검색 우월성/실제 절감·Alpha.2 효과를 주장하지 않는다. P2 원래 평가 점수·정답 그룹을 변경하지 않음. P3에서 문제 중심 발견과 원문 감사 간 균형을 독립 검증한다.
