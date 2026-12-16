# 금융·체계 구축 적용 연구 — P4 개발용 smoke

2026-12-16 KST. 이 세션에서 Alpha.1의 원칙을 참고하여 가상 한국 재무관리 과제에 실제 탐색/감사를 수행했다. 독립 세션 아님, 정식 A/B/D 아님, 사전 기준 동결 전 탐색이므로 효과 채점 불가. 실제 사용자 금융정보 사용 없음. 투자·세무 자문/신고 계산 인증 아님.

## 결과: 권장 구조 후보

거래 원장/예산(기존 로컬 도구) + 귀속연도별 국내 세법 규칙(근거 식별자와 적용 조건) + 개인납입/이연퇴직소득/계좌이체의 분류 + 공식 연말정산 결과 대조. 계산 원장은 결정적 코드/수식, AI는 분류 후보·근거 조사·오류 점검에 활용. 금융상품 선택/거래 실행 제외.

| 하위 문제 | 실제 조사 성과 | 판단 |
|---|---|---|
| 거래 원장과 월 예산 | Actual Budget 공개 원문·LICENSE 및 API 문서 | 로컬 예산/CSV·파일 import·reconciliation 재사용 후보. API의 addTransactions는 dedup 안 함, importTransactions는 imported_id 및 근사 매칭, dryRun 지원. 삭제 거래 재수입 옵션과 한국 은행 지원 확인 필요. 같은 원화 금액·날짜의 합법적 두 거래를 잘못 병합하지 않는 테스트 필요. |
| 국내 세무 계산 | UpstageAI/korean-tax-calc-mcp 실제 코드/테스트 일부 및 MIT | 연도별 규칙, 소득/연금소득 및 기타 공제 계산의 재사용 후보. 읽은 연금소득 테스트는 수령 단계 제20조의3 등이며 납입 세액공제 제59조의3이 아님. 조사 파일에서 직접 납입 세액공제 구현을 확인하지 못했으므로 전체 프로젝트에 없다고 단정하지 않음. |
| 법령 판/근거 및 검산 | hany202507/finance-ai-skills 실제 Skill 및 근거 JSON, MIT | 조문 시행일·최근개정·확인일·출처 스냅샷 및 대조 링크의 구조 참고. 일부 기능은 법제처 인증값/외부 커넥터 필요, 원장 전송/설치 없이 참조. 소득세 납입 공제의 완성 계산기라고 주장하지 않음. |
| 제59조의3 및 연말정산 | 국가법령정보센터·국세청·생활법령 검색 결과 | 2026 귀속의 연금저축/합산 공제한도, 소득 구간, 제외 재원, ISA 전환 및 실제 공제 가능 세액을 분리해야 함. 공식 페이지 직접 열기 실패로 원문 승인 보류. 검색 결과는 D0/발췌 확인, 전체 법령 검증 아님. |
| 다른 후보 | kosimpletax, Beancount/Fava, seungyun-shin/year-end-tax | 검색 결과만. 간이세액과 확정세액은 별개. 개인 계산기 GitHub 404 및 웹 열기 실패. 사용 가능/정확/권리 확인 불가. |

## 실제 조회 근거

Actual Budget https://github.com/actualbudget/actual/tree/70588d5ea87d08a507bd62921e0732ea1ea775a2 (2026-12-15 UTC); README 57e95060c5009be43140f4140eaf8c3d170a4a79, LICENSE.txt 3898f370d3cef6eaa0cbe60b936512bba6383cfa (MIT 형태). 공식 https://actualbudget.org/docs/transactions/importing/ 및 https://actualbudget.org/docs/api/reference/ 실제 본문 열기 성공; API docs lines 205–217, 311–335, 938–948. D1, 실제 버전 동작/보안/KRW 스케일/한국 공급처 미실행. API 문서와 조회 repo commit의 일치 미확정.

UpstageAI/korean-tax-calc-mcp https://github.com/UpstageAI/korean-tax-calc-mcp/tree/cfef45126f4c593d9cb1c81727e06cc68b3c4a1b (2026-12-13 UTC). README 3984d5aab8996213d881e6671696a67fa12bd481, MIT LICENSE 64840e3579717f39e12543b5a4c3c12f3f27ce67. tests/test_b1_pension_income.py 93b3b0d9138917bbf94bc3e2b3c972dd38f26c2d, tests/test_special_tax_credit.py 68a40dce38d01422224cca2f434a2a737d5c7c1c 일부, engine/calc_income.py be11c81374d4206e03b01c23b06f1b5c779360cd 관련 부분, tools_income.py 5e41fec06a3c462ba910978506335345afbfb507, data/personal_income_rules.json a3726cc3885b9e7b0d89961a5eca1e69e58497cb, docs/AUDIT_2026-10-28_income_by_year.md c3feff91af7562b2602107ef586f4ea7f6b3873a 관련 문자열 조사. D2 부분. 2016~2026 입력 범위를 벗어나면 오류를 반환하는 연금소득 함수 및 귀속연도 경계 테스트 확인. 전체 계산기나 개인정보 경계 검증 아님. 설치/실행 없음.

hany202507/finance-ai-skills https://github.com/hany202507/finance-ai-skills/tree/c1d597f8a23337f6d2e112453a37537e6b96fb3b (2026-12-02 UTC). README 7ceaa898121543842f431e86afe9294931784309, LICENSE 40984c4ca5c434a11a995b53b0661e7cc49d5473 MIT. skills/법령검토/SKILL.md 03e83d17fe087283e40f5927f5d924eba272adb0, skills/급여대장 및 원천세신고/references/근거목록.json b26468dc4d6255a0bf4ddc64a7171398e5e6b39b 앞부분 D2. 원천의 판 고정·적용일·부칙·상충 해석 고려가 유용. 두 공급자가 동일 법제처 원문을 이용하면 독립 법적 근거 두 개가 아님. 설치 지시 실행하지 않음.

공식 법령 검색: https://www.law.go.kr/LSW/lsInfoP.do?ancYnChk=0&efYd=20260101&joNo=005902&lsiSeq=280411 ; https://www.law.go.kr/LSW/lsInfoP.do?ancYnChk=0&chrClsCd=010202&efYd=20260701&lsiSeq=280405 ; https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1028334881 ; https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7889&mi=2304 ; https://www.easylaw.go.kr/CSA/template/hwp/csm/2056/3-1-1-2/parsed/content.view.html. 직접 open/find 실패. 검색에서 한도(연금저축 600만/합산 900만), 국세 공제율(12/15%), ISA 만기 전환 특례 일부 확인. 개정/부칙·제60일 요건·제61조 실제 공제 한도 및 이연퇴직소득 제외 전체 원문 미승인. PDF 검색 결과는 열거나 분석하지 않았다. 공식 원문이 확보되지 않아 실제 세액 로직의 출시 차단.

## 구체적 남은 작업 및 수락 테스트 후보

1. 원본 거래 ID/계좌/날짜/통화/금액/이체 관계/확인 상태 기록. 동일 파일 재입력, 동일 일자·동액 다른 거래, 계좌 간 이체 이중계상, 원화 정수·API 금액 스케일 검증.
2. 연금 납입 이벤트에 귀속연도, 계좌 유형, 개인 부담금/이연퇴직소득/계좌이전/ISA 전환 등 유형, 증빙 및 정정 이력. 거래 합계를 공제대상 납입액과 같다고 간주 금지.
3. 법령별 시행일/귀속연도, 원문·근거·수치·단위·예외를 버전 고정. 경계값 600만/900만, 총급여 5500만 경계, 비근로소득 구분, 세액 부족, 이연퇴직소득, ISA 전환, 잘못된 연도에 대한 fixture 설계. 세액 확정 계산은 공식 원문 확인 후.
4. 공식 홈택스/원천징수영수증과 가상 데이터의 계산 결과 대조, 차이 분류 및 전문가 검토. 자동 금융상품 거래·신고 없음.
5. 개인정보/권리: 실제 파일은 로컬, 외부 AI에는 합성 또는 필요한 비식별 정보만, 외부 연결·동기화 옵션 검토. 실제 네트워크 차단 테스트 전 로컬 안전 인증 금지.

## 프로토콜 개선 관찰 (새 규칙 확정 아님)

가장 중요한 차이는 유사 키워드가 동일 기능을 보장하지 않는다는 것. 연금소득 계산과 연금 납입 세액공제를 구별해야 한다. 또 공식 자료 검색은 성공해도 직접 원문 접근이 막혔다. 분야 특화 도구(법령 API/실무 Skills)를 통해 대체 경로 후보를 발견했으나 인증값/승인 없이 연결하지 않았다. 기존 Alpha.1의 원문·검증·권한 원칙에 이미 해당; 신규 규칙 추가보다 실제 준수 여부 평가 우선. 종료는 중요 법령 원문 미확보/외부 실행 미승인, 현재는 설계 후보만 가능. 연구 충분성이나 독립 성능을 주장하지 않는다.

실제 탐색: web fast 질의 11개(한국 연금계좌 법령/연말정산 4, 한국 세무 계산 및 원장 4, Actual API/생활법령/이연소득 3); 직접 open/find 9회(Actual 2개 성공, 나머지 실패). GitHub 4개 repo commit 조회(1개 404), 3개 tree, 6개 README/LICENSE, 추가 8개 코드/문서 조회. 코드 및 자료의 일부만 감사. 이 개발 smoke는 정식 pilot 예산 집행이 아니며 직접 조회 총량은 P2/P4 정식 한도와 동일하지 않다. P4 기준은 이 연구 후 작성; holdout 불가.
