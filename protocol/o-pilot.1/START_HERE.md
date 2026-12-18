# UDRP-O pilot.1 — 지속 활용 시작점
2026-12-18 / 실험 후보. 기존 정식 연구 기준의 대체 출시가 아니다.

## 처음 사용할 때
모델 설치, 프로그램 개발, 파일 업로드, 별도 API가 필요하다는 뜻이 아니다. GitHub 원문 접근이 가능한 채팅이면 **사용자의 자연어 요청 + O 파일의 저장소 링크**만 전달하고, 모델이 실제 원문을 먼저 조회하도록 한다. 같은 요청에 방법론을 직접 분류하여 붙일 필요는 없다.

첫 채팅에 붙일 형식:

```text
[내가 하고 싶은 일을 자연스럽게 설명]

UDRP-O를 적용해 줘.
https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-O-pilot.1.md
이 파일 전문을 먼저 읽고 적용해. 지금은 요청 분석·필요한 질문·방법론 선택까지만.
```

O의 답변에서 중요한 질문이 있으면 자연스럽게 답한다. 질문이 없으면 O가 정확한 파일명과 복사할 요청문을 제공한다. 파일을 어떻게 선택할지 사용자가 전문 판단할 필요가 없다. GitHub 접근 방식의 추가 안내일 뿐, 동결된 O 파일 자체의 내용은 변경하지 않았다.

## 다음 단계: 실제 연구 실행

### 새 채팅 (기본 비교 실험 방식)
O가 만든 독립 연구 요청문을 붙이고 아래 표에서 **O가 선택한 파일 전체의 고정 링크**를 더한다. 출발점이 같아야 할 때는 항상 같은 커밋을 사용한다. 다른 대화/기억을 가정하지 않는다.

```text
[O가 만들어 준 연구 요청문]

선택된 UDRP 방법론의 원문을 아래 고정 GitHub 파일 경로에서 읽고 실제 연구를 진행해.
[O가 선택한 고정 파일 링크(복수 가능)]
조회에 실패한 파일은 읽었다고 하지 말고 알려줘.
```

### 같은 채팅 (편의성 대안, 아직 비교 성능 미검증)
O의 분석·인터뷰가 끝난 것을 확인한 뒤 다음 메시지:

```text
진행. 방금 확정한 연구 요청을 유지하고, 네가 선택한 전문 방법론 파일들을 아래 동일 고정 커밋에서 전문 조회한 뒤 연구를 실시해. 
저장소: degong2-code/universal-deep-research-protocol
ref: ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89
파일 폴더: protocol/o-pilot.1/
범용 대체 파일: protocol/candidates/UDRP-alpha.4.md
```

O 원문 조회와 A~D 선택은 분석 단계, 실제 연구는 위 후속 단계다. O가 자동 연구까지 완료한 것으로 착각하거나 권한을 확대하지 않는다. 새 채팅 인계 보존과 동일 채팅 편의성을 따로 비교한다.

## 원문 접근 경로 및 실패 대응
1. GitHub 직접 연결/저장소 파일 조회 도구가 있는 경우 정확한 repo/ref/path로 UTF-8 전문을 읽는다. 검색 결과, README 요약, 파일명만 보고 읽었다고 하지 않는다.
2. 다른 AI 환경에서는 아래 GitHub 고정 링크 또는 raw.githubusercontent.com의 동일 경로로 원문 조회를 시도한다. GitHub 저장소는 Public이지만 **모든 AI 채팅에서 원문 검색/조회가 보장되는 것은 아니다.**
3. 본 회차의 실제 관측: GitHub 연결의 정확한 고정 커밋 파일 7개 조회 성공; 일반 웹 도구에서 O의 raw URL 및 blob URL 2개 조회 실패. 따라서 실패하면 사용자가 해당 MD 파일을 내려받아 동일 원문을 첨부/붙여넣는다. 사용자에게 링크가 존재하지 않는다고 단정하지 않는다. 접근 불가를 해결하지 못했다면 O 또는 연구 원문을 적용했다고 주장하지 않는다.
4. 사용자가 실제로 첨부한 비공개 요청/자료는 별도 공개 GitHub 이슈·파일로 올리지 않는다. 공개 저장소는 방법론과 익명/가상 연구 자료만 관리한다. 읽기 권한은 쓰기 권한이 아님. 

## 고정 후보 파일 등록표
고정 ref: `ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89` — 다섯 후보가 처음 모두 존재하는 커밋. Git blob 값은 원문 무결성 식별자로서 Git commit과 다른 값이다. 
| [UDRP-O-pilot.1.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-O-pilot.1.md) | `protocol/o-pilot.1/UDRP-O-pilot.1.md` | `ac343e5e91f329e12b657f8bc3b0c44d2221df94` |
| [UDRP-A-pilot.1.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-A-pilot.1.md) | `protocol/o-pilot.1/UDRP-A-pilot.1.md` | `d040b543490b82a0d1dceb7c5ef8b35926878c6d` |
| [UDRP-B-pilot.1.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-B-pilot.1.md) | `protocol/o-pilot.1/UDRP-B-pilot.1.md` | `7c74b08cbc5943c103682aaaefe1385648b61079` |
| [UDRP-C-pilot.1.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-C-pilot.1.md) | `protocol/o-pilot.1/UDRP-C-pilot.1.md` | `604ce499c792cb7c8dcf6ee8f879ac929b2ba468` |
| [UDRP-D-pilot.1.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/o-pilot.1/UDRP-D-pilot.1.md) | `protocol/o-pilot.1/UDRP-D-pilot.1.md` | `473c445a41fa1427187615be62f21675e843e86e` |
| [UDRP-alpha.4.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/candidates/UDRP-alpha.4.md) | `protocol/candidates/UDRP-alpha.4.md` | `3becdba47360be9830fca96119869572bcbc90c8` |
| [UDRP-Cmp.md](https://github.com/degong2-code/universal-deep-research-protocol/blob/ab69f8c8a67a7a61b004336bd9aa9d5c9fef6e89/protocol/candidates/UDRP-Cmp.md) | `protocol/candidates/UDRP-Cmp.md` | `3b2e91f17159011ec7b50c28101ea27cbd229b64` |

- `UDRP-O-pilot.1.md` 분석만; A 재사용, B 정확한 규칙·사실, C 상충 근거·불확실한 판단, D 정식 계산·최적화. 복합이나 미분류 시 적절한 조합/기존 Alpha.4 fallback. Cmp는 비교 기준이지 O의 전문 파일 등록 대상 아님.
- 후보 원문은 비교 중 변경하지 않는다. 사용성과 방법론 개선은 새 버전으로 작성하고 새 ref를 명시한다. 루트 README는 현재 후보를 찾는 진입점일 뿐 최신 버전 자동 선택이나 성능 승인을 의미하지 않는다.
- GitHub 직접 조회 가능한 경우 별도 첨부 부담을 줄일 수 있으나 원문 자체의 입력·읽기 비용, 모델의 컨텍스트·도구 사용량은 남는다. 링크 방식/첨부 방식의 실제 자원·성공률은 별도 측정. 
