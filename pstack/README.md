# pstack

[pstack](https://github.com/cursor/plugins/tree/main/pstack)는 Cursor 공식 플러그인 리포지토리 `cursor/plugins` 안의 스킬 묶음입니다(마크다운 60여 개). 이 폴더는 그 구조와 실제 사용법, 그리고 OpenCode·GitHub Copilot CLI에 얹는 방법을 정리한 문서를 담고 있습니다.

## 문서

- **[pstack 매뉴얼 — 그리고 OpenCode + GitHub Copilot에서의 적용](pstack-manual-opencode-copilot.md)**

  | 장 | 내용 |
  |---|---|
  | 0 | 30초 요약, 영상 주장과 리포지토리 실측의 차이 |
  | 1부 | 만든 사람·철학·gstack과의 차이·전체 아키텍처·라우터가 강제하는 규칙 |
  | 2부 | 설치, `/setup-pstack`, `/poteto-mode` 작동 방식, 실전 흐름, 스킬 카탈로그, 원칙 24개, 자율 실행, 한계, **실전 활용 사례(검증된 영상 8편)** |
  | 3부 | OpenCode 2 / GitHub Copilot CLI 설치, 런타임별 차이, 실질 효과와 비용 계산, 도입 전략, 트러블슈팅 |
  | 4부 | 1차·2차 참고자료, **영상 출처 8편(제목·채널·조회수·게시일·URL)**, 확인하지 못한 것 |

  작성 기준일 2026-12-09 · 영상 출처 검증 2026-12-10 · 검증 리비전 pstack **v0.15.51**(`cursor/plugins` 커밋 `ecaecf2`).

- **[같은 문서의 HTML 판 (단일 파일)](pstack-manual-opencode-copilot.html)**

  사이드 목차와 정돈된 표, 인라인 SVG 다이어그램 8개를 갖춘 조판본입니다. 외부 리소스 없이 브라우저에서 바로 열립니다.

  | 그림 | 내용 |
  |---|---|
  | 1 | gstack(역할 분할)과 pstack(작업 유형 분할) 비교 |
  | 2 | 전체 아키텍처 — 라우터 → 플레이북 22 → 스킬 35 · 원칙 24 · 서브에이전트 2 |
  | 3 | prototype에서의 원칙 반전 |
  | 4 | bug fix 6단계 실증 루프 |
  | 5 | `pstack-models.md`와 OpenCode·Copilot 런타임 매핑 |
  | 6 | `arena`·`swarm` 교차 검증 구조 |
  | 7 | 실행 유형별 대략 비용 |
  | 8 | 도입 판단 플로차트 |

## 요점

- pstack은 프로그램이 아니라 **마크다운 묶음**입니다. 라우터 하나(`/poteto-mode`)가 작업 종류를 판별해 해당 플레이북 단계를 할 일 목록으로 복사하고, 나머지 스킬은 필요할 때만 호출됩니다.
- 새 앱을 만들어 주는 0→1 도구가 아니라, **이미 돌아가는 코드를 이해·수정·검증하는 1→N 흐름**입니다. 실질 효과는 "검증 루프"에서 나옵니다.
- OpenCode는 `michael-denyer/pstack-claude`의 네이티브 플러그인(권장, OpenCode 2 전용), Copilot은 `copilot plugin marketplace add` 경로가 정식입니다. 토큰 비용은 대체로 2~5배입니다.
- 실제 사용 예시는 유튜브 8편(한국 4·해외 4, 2026-12-10 조회수 확인)에서 검증해 매뉴얼 2.9절에 정리했습니다. 공통 결론은 "검증 스킬을 먼저 만들고, 요청은 한 줄 + 완료 조건으로 주고, 스킬은 골라 쓴다"입니다.
