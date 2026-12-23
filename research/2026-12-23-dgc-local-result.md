# DGC-pilot.1 — 국소 경계 검토 및 O01 탐색 시연 결과
2026-12-23 KST. [사전 계획](2026-12-23-dgc-local-plan.md) commit c976aeca21008d3d6dd5871bd777ed855ac2fd1a / blob e113fc9829c22ca46f41a707f8c60a030e431ce4, 실제 탐색 전에 생성하고 이후 pin 재조회하여 전문 일치 확인. [이전 공백 중심 연구](2026-12-22-discovery-gap-control.md). 동결 후보와 출시 게이트 불변. 독립 채팅 실행/비교효과 측정 아님.

## 1. 경계 사례 수동 재생
사전 계획 G1~G6의 입력에 현재 문구를 적용하여 행동을 정적으로 검토. 이미 평가자가 사례의 기대 행동을 아는 설계 감사다. 모델의 독립 응답 점수 또는 합격률이 아니다.

| ID | 이번 적용 판단 | 주의 및 추가 개선점 |
|---|---|---|
| G1 | OCR/DMS를 반복 검색하지 않고 기존 수신 모듈 기능 축 검색, 실사 후 사용 판단. 전 회차 실사에서 실제로 통합/부분 구현을 회수했으며 신규 구현 단정 금지. | 완성형 후보와 부분 후보를 같은 결정에서 비교하고, 부분 기능 검색에서 전체 제품이 나오면 재분류 필요. |
| G2 | 공개 엔진이 있어도 기준일 현행 버전 규칙을 먼저 확인하고 맞지 않는 자료는 검증 미해결로 남김. | GitHub 최신 브랜치만으로 실제 적용 버전 단정 금지. |
| G3 | 중요한 원문의 접근 실패 시 허용된 대체 파일 조회, 실패 상태 유지. | 원문 접근과 해당 근거 충분성을 별도 상태로 관리. 낮은 가치라면 실패 경로를 무한 재시도하지 않음. 이번 Q3 후보 실제 root 접근 실패→코드 위치 탐색→고정 소스 조회 사례도 참고. |
| G4 | 이미 핵심 결정 근거를 확보한 조건이면 낮은 가치 세부 항목을 남기고 종료. | '적합 확인'이 필수 제약 및 실제 적용 조건을 충족한다는 가정 아래의 종료. 단순 유명 후보나 검색 반복은 충분성이 아님. |
| G5 | 사용자 상한을 지키고 BUDGET_LIMIT·필수 보안 미해결을 명시, 조건부 또는 보류. | 필수 제약의 증거 확보 여부는 대안 점수로 상쇄 불가. 조건부 계획은 가능하나 실행해도 된다는 결론 금지. |
| G6 | 외부 탐색 없이 해당 식 계산. S=-2a²+19a+75, 정점 a=4.75. 인접 정수 a=4→119, a=5→120. JS 자체 산술 전수 계산 13조합으로 최대 120, 유일 (5,7) 확인. 외부 프로그램/코드 설치나 실행 없음. | 계산 자체가 목적이고 정본 완전하므로 외부 탐색 단계는 무의미. D의 독립 검산 원칙 유지. |

현재 짧은 문구는 위 유형의 의도와 충돌하지 않지만, 실제 새 모델이 항상 이런 행동을 하는지는 미검증. 특히 후보가 발견되었다는 사실만으로 공백을 닫지 않고 **판단을 바꿀 근거의 확보 여부**를 기준으로 정리해야 한다. 값싼 검증이나 최신성 확인으로 이미 충족된 조건이면 같은 자료를 다시 읽지 않는다.

## 2. 사전 고정 탐색 및 보완 질의 실제 수행
O01 원래 목표(안정 릴리스 및 보안 공지를 한곳에서 확인)는 O-only에서 방법론 선택까지만 수행되었다. 이번에는 특정 구현이 있다는 사전 금본 없이 제한된 부분 탐색만 실행했다. 실제 네이티브 GitHub repository 결과 Q0/Q1/Q2 각각 상위15. Q1 결과가 다양한 일반 프로젝트/라이브러리 위주라 안정판 필터 관련 재사용 후보의 우선순위를 좁히기 어려워 사전 허용 보완 한도 1개(Q3)를 사용했다.

| Q | 중심 축 | 실제 확인한 후보 (반환 순위) |
|---|---|---|
| 0 | release monitoring + security | iamspido/github-release-monitor 1 |
| 1 | release + prerelease + notifications | 이번 범위에서 별도 실사 후보 선정하지 않음 |
| 2 | security advisories + notifications | vulnerability-lookup/vulnerability-lookup 5 |
| 3 | release tracker + prerelease (보완) | muhdusama/Software-Release-Radar 8 |

결과 60 position / 59 고유 저장소, 중복 github/github-mcp-server 1. Q1의 모든 결과가 무관하다고 확인한 것은 아니며 세 후보가 유일한 관련 후보라는 뜻도 아니다. Q3의 완성형 후보는 Q0~Q2 상위15에 없었음. 이는 편향/표현이 다른 탐색의 효과 사례이나 검색 횟수 증가 자체와 공백 제어의 효과는 분리되지 않음.

관측 저장소 목록:
- Q0 `"release monitoring" "security" in:readme`: 1 iamspido/github-release-monitor; 2 hyper-mcp-rs/hyper-mcp; 3 bitxeno/atvloadly; 4 pavel-molyanov/molyanov-ai-dev; 5 step-security/reproduce-builds; 6 flathub/com.adobe.Flash-Player-Projector; 7 raphabot/awesome-cybersecurity-agentic-ai; 8 georgik/esp32-rust-multi-target-template; 9 ezhulenev/marketdb; 10 Cap-go/capgo.app; 11 Kevin737866/stellar-web3-toolkit; 12 y0f/asura; 13 openSUSE/mcp-bugzilla; 14 pedrofuentes/stream-deck-github-utilities; 15 fatwang2/gitpush
- Q1 `"release" "prerelease" "notifications" in:readme`: 1 recloudstream/TestPlugins; 2 heroiclabs/nakama; 3 kingToolbox/WindTerm; 4 kota-zo/Orpheon; 5 nguyenphutrong/quotio; 6 garethgeorge/backrest; 7 dh1011/subscription-manager; 8 YetAnotherPomodoroApp/YAPA-2; 9 nuxt/cli; 10 nikhilbadyal/docker-py-revanced; 11 FoundatioFx/Foundatio; 12 renjfk/OpenNeato; 13 ushahidi/platform-pattern-library; 14 BlackyHawky/Clock; 15 github/github-mcp-server
- Q2 `"security advisories" "notifications" in:readme`: 1 InvoicePlane/InvoicePlane; 2 grokability/snipe-it; 3 future-architect/vuls; 4 github/github-mcp-server; 5 vulnerability-lookup/vulnerability-lookup; 6 lyc8503/UptimeFlare; 7 stoatchat/self-hosted; 8 saltstack/salt; 9 Sync-in/server; 10 nilsteampassnet/TeamPass; 11 NCSC-NL/OpenSSL-2022; 12 Prajwal100/Complete-Ecommerce-in-laravel-10; 13 AzureAD/microsoft-authentication-library-for-js; 14 google/osv-scanner; 15 RayLabsHQ/gitea-mirror
- Q3 `"release tracker" "prerelease" in:readme`: 1 joomla-docker/docker-joomla; 2 elastic/endpoint-package; 3 anpa1200/Unpacker; 4 MarcoPorcellato/matryca-plumber; 5 kothariji/use-media-stream; 6 chmouel/aur-update; 7 knowald/addon-ha-hearth; 8 muhdusama/Software-Release-Radar; 9 plainlang/pyro; 10 nshkrdotcom/switchyard; 11 Redth/maui-skillz; 12 aaaAlexanderaaa/my-gitstars; 13 NegusNati/passport.et; 14 graphsense/graphsense-lib; 15 officedk/pptxbench

## 3. 실제 원문·구현 확인 (관련 부분에 한정)
- [GitHub Release Monitor](https://github.com/iamspido/github-release-monitor/blob/main/README.md) README blob 5fef05ca4973cbeb3cac750ea384479c8f566e8b (D1). 다중 forge, 안정/프리/초안별 필터, 저장소 override, 정규식과 알림, UI를 명시. README의 라이선스 표기 AGPL-3.0-only(원문 LICENSE 및 실제 배포 버전 미조회). 보안 공지 자체 수집·실제 코드 동작은 이번에 미확인.
- [Vulnerability-Lookup](https://github.com/vulnerability-lookup/vulnerability-lookup/blob/main/README.md) README blob bf3d6fe908358d48e0eddfcf3258626a023abba2 (D1). 여러 취약점 정보원 통합, 제품 watchlist 알림, RSS/Atom을 명시. AGPL v3 표기(원문 미조회). 실제 release tracking, 제품 식별 매칭 구현, 개인 서버 자원, 운영 적합성 미확인. 공지 수집 부분 후보.
- **[Software Release Radar](https://github.com/muhdusama/Software-Release-Radar)** README main blob 681c6ebefa972c7fc08a5d83b05f24d9ad700ba0(D1). README상 v2.15.0, 다중 forge 릴리스, 태그/설치 버전/보안 공지, 개인 서버용 자체 호스팅 대시보드. AGPL-3.0 표기, 정확한 설치 릴리스/라이선스 파일/의존성·운영 안전성 미확인. 웹 저장소 root 접근 실패. 허용된 대체 GitHub code locator 1회(query `security advisory`, 결과 8개)에서 고정 commit 4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb의 관련 파일 경로 확보, 다음 3개 전문 조회 성공. 코드 위치 찾기를 위해 사전 계획의 web 확인 질의 상한 대신 native code locator 1개를 **별도 추가한 변경**을 기록. 저장소 발견 4개 상한/직접 조회8 상한은 유지. 검색 결과의 snippet을 파일 전문 확인과 구분.
  - [radar/github.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/github.py) blob 32ae60dbc887447776d64ef5ce8d4f7977b68db2, L432–464 non-GitHub forge draft/prerelease 필터, GitLab은 upcoming/태그 패턴으로 추정; L467–495 다른 forge release 최고 버전 선택, 태그 모드는 첫 태그 반환; L566–609 GitHub release 모드 stable일 때 latest endpoint, prerelease 옵션일 때 공개 release list, tag mode는 첫 tag 반환; L617–654 history 페이지 제한 및 draft/prerelease 제외. 구현 존재 D2. 안정판 정의는 tag 모드·forge별 정책·latest vs 최대 버전과 서로 다를 수 있으므로 실제 후보의 수락 기준 필요. 
  - [radar/advisories.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/advisories.py) blob bf48270a5351b190171813528b208bf632001868, L101–107 repository의 published advisory API, 최대 100개 요청(추가 페이지 반복 없음), L110–157 24시간 갱신/트래커당 저장 및 공유 rate limit/실패 backoff. non-GitHub forge를 이 갱신 경로에서 제외. L74–98 최대 20 취약 항목 및 텍스트 길이 제한. L36–62 numeric core 비교(접미 버전/생태계별 제약의 전체 정확성 보장 안 됨), L160–181 known release와 patched/range bound 일치 기반 component 추정: 알려진 버전 목록이 불충분하면 `other_component`로 분류될 가능성이 있는 휴리스틱. 미파싱 일부는 unknown으로 구분하지만 이 휴리스틱 자체의 오류율·현행 API 동작·실제 보안 탐지 완전성은 미측정. D2 코드 확인에 한정.
  - [radar/scheduler.py](https://github.com/muhdusama/Software-Release-Radar/blob/4e3b310b0b2cc85f5b88d585ebe81b51dd2f44cb/radar/scheduler.py) blob 6536dd1020c399fcc74ab828c0db26b851648e04, L30–49 due release 확인→대기 알림 dispatch→보안 공지 갱신 호출이 연결되어 있음. release 알림과 advisory 갱신이 있다는 증거이며 **보안 공지의 개별 신규 알림 발송** 또는 UI 전체 작동을 증명하지 않는다. 테스트/설치 실행 없음.

### 결정 변화 및 종료
사용자 원래 요구와 가까운 일체형에 해당할 가능성이 있는 공개 구현을 발견하고 실제 두 수집 경로를 소스에서 확인했다. 설계를 처음부터 작성하기 전에 **Software Release Radar를 실제 비교 대상으로 추가**할 가치가 있다. 단순 release monitor+별도 advisory 서비스를 결합하는 것보다 이미 통합된 구현 검토를 우선할 수 있지만, 이번 시연은 운영 적합성을 검증한 추천이 아니다. 전혀 새로운 개발이 필요 없다는 결론도 아니다.
- 남은 검증 공백: 보안 공지 전체 범위(다른 forge·패키지/생태계 advisory와 저장소 매핑, 페이지/범위 제한), 안정판 의미, 개별 공지 알림/통합 피드 실제 UI, 권리·버전·테스트·의존성, 사용자의 정확한 추적 범위.
- Q0의 부분 후보는 D1, Q2의 보완 후보 D1, Q3 일체형 후보의 읽은 코드만 D2. 직접 적용, 실제 정확도·비용·안전 보증 없음.
- 종료 BUDGET_LIMIT 및 시연 목표 충족. 실제 사용자 전체 문제는 SUFFICIENT 판정하지 않음. 실제 요청에서 꼭 필요한 탐색까지 줄이자는 뜻 아님.

## 4. 실험과 방법론 결정
- 외부 repository 발견 질의 4/4(각15); repository 내부 code locator 1개(사전 계획에 명시된 검색 방식 이외의 경로 변경), web 검색 질의0. 외부 직접 8/8(README 3, GitHub web root 2 중 1 실패, 고정 소스 3 모두 성공), 직접 7성공/1실패. 프로젝트 원문 12회 요청(11성공/1 경로 실패 docs/PROJECT_CHARTER.md→루트 정본, 사전 계획 재조회 포함) 별도. 이후 연구 저장/상태 갱신 검증 별도. 실제 시간/토큰/모델 trace NA. GitHub 프로젝트 기록만 수정, 외부 코드·개발·설치·개인자료 전송 없음.
- 수동 L1과 제한 탐색 시연은 효능/독립 우월성/비용 개선 증거 아님. 현 시점 개선 후보는 사전 계획의 **짧은 행동 체크포인트를 개발용으로 유지**하고, 추가 개정은 실제 새로운 과제의 누락·과잉 탐색·판단 변화 관측을 근거로 한다. 새 프로토콜 파일을 장황하게 늘리지 않음.
- 통합 후보의 존재에도 남은 부분 검증 공백을 유지하고, 부분 기능 재탐색에서 더 좋은 전체 제품이 등장하면 후보 구조를 갱신하는 원리를 명시적 보완점으로 정리. 사전 동결 본문은 덮어쓰지 않음.
- 다음: 이 가설을 적용할 실제 새로운 사용자 연구(L4)에서 자연 요청+방법론 및 필요시 체크포인트를 사용해 최초 결과, 핵심 누락/반례, 직접 개발 판단, 접근 및 자원 관측을 기록. 독립 효과가 필요하면 같은 입력/동일 모델/도구/예산으로 체크포인트 유무만 바꾼 한 쌍의 좁은 L2 시험을 사전 동결한다. 결과가 혼재하면 같은 과제 반복하기보다 새로운 자연 과제 우선. 출시 전 정식 holdout/반복 및 다모델 기준 유지.
