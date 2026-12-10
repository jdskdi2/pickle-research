# pstack 매뉴얼 — 그리고 OpenCode + GitHub Copilot에서의 적용

> 작성 기준일 2026-12-09 · 영상 출처 검증 2026-12-10(조회수는 확인 시점 값, 2.9절·4-3절)
> 검증 기준 리비전: `cursor/plugins` **pstack v0.15.51**, 커밋 `ecaecf2`(2026-12-07)
> 포팅 기준: `michael-denyer/pstack-claude`(2026-12-08 푸시), `kyeshmz/opencode-pstack`(미러 `.upstream-sha` a3f1496)
>
> 1차 출처(공식 리포지토리·원저자 글·공식 문서)를 직접 확인한 내용만 사실로 적었습니다. 그 밖의 주장은 `[영상]`, `[2차]`, `[추정]`으로 표시했고, 확인하지 못한 것은 "확인 불가"로 남겼습니다.
>
> HTML 판(다이어그램 8개 포함): [`pstack-manual-opencode-copilot.html`](pstack-manual-opencode-copilot.html)

---

## 0. 30초 요약

- pstack은 프로그램이 아니라 마크다운 묶음입니다. Cursor 공식 플러그인 리포지토리 `cursor/plugins` 안의 `pstack/` 폴더 하나이고, 실체는 `SKILL.md` 60개, 에이전트 정의 2개, 플레이북 22개입니다. 설치해도 모델이 바뀌거나 무언가가 자동으로 실행되지는 않습니다.
- 핵심은 라우터 하나(`/poteto-mode`)입니다. 스킬 60개 중 59개가 `disable-model-invocation: true`로 잠겨 있어, 라우터가 작업 종류를 판별해 해당 플레이북의 단계를 그대로 할 일 목록에 복사하고, 각 단계가 필요로 할 때만 나머지 스킬을 호출합니다.
- 설계 범위는 0→1이 아니라 1→N입니다. 새 앱을 만드는 플레이북은 없습니다. 이미 돌아가는 코드를 이해하고(`/how`, `/why`), 설계를 확정하고(`/architect`, `/arena`), 고치고(`bug fix`, `/tdd`), 실제 앱을 띄워 증거를 남겨 검증한 뒤(`/create-verification-skill`), 작은 커밋으로 PR을 여는 흐름입니다.
- 원저자는 Lauren Tan(poteto)입니다. Meta(React 팀) → Netflix → Cursor를 거쳐, Cursor가 SpaceX에 인수된 뒤 SpaceX AI에서 일합니다. 2026-05-27 "우리 엔지니어링 팀이 지난주 내 스킬을 1만 번 썼다, 그래서 오픈소스로 낸다"는 글로 공개했습니다.
- OpenCode에는 두 갈래가 있습니다. `michael-denyer/pstack-claude`의 네이티브 OpenCode 2 플러그인(권장, 라우팅과 서브에이전트 등록까지 됨, OpenCode 1 미지원)과 스킬만 복사하는 방식(라우팅이 없어 `/poteto-mode`를 매번 직접 불러야 함)입니다.
- GitHub Copilot에서는 `pstack-claude`가 사실상 유일한 정식 경로입니다. `copilot plugin marketplace add` → `copilot plugin install`이며, CLI와 Copilot 앱이 `~/.copilot`을 공유합니다. 검증된 CLI 버전은 1.0.87~1.0.92이고 알려진 결함이 있습니다(3.4절).
- 실질 효과는 검증 루프에서 나오고, 비용은 대체로 2~5배입니다. `arena`/`interrogate` 같은 다중 모델 검증은 벤더가 다른 모델이 있을 때만 성립하며(같은 벤더면 "다양성 미확립"으로 보고), 토큰 비용은 플랜 크레딧을 빠르게 소모합니다(3.6절).
- 실제 사용 예시를 보여주는 영상 8편(한국 4·해외 4)을 조회수·설명란·챕터까지 확인해 2.9절에 정리했습니다. 영상들이 공통으로 말하는 것은 "검증 스킬을 먼저 만들고, 요청은 한 줄 + 완료 조건으로 주고, 스킬은 골라 쓴다"입니다.

---

## 0-1. 영상 주장과 리포지토리 실측의 차이

필수 포함 영상은 실재하며 아래와 같이 확인했습니다.

| 항목 | 확인 결과 |
|---|---|
| 제목 | 「요즘 자꾸 뜨는 pstack 어설프게 말고 제대로 파헤쳐 보기」 |
| 채널 | 김플립 - LLM 코딩 (@codefundkimflip, 구독자 2.23만) |
| 게시일 | 2026-10-22 |
| 조회수 | 216,828회 (2026-12-10 확인, 21.7만 표시) — 2026-12-09 조회 때는 212,113회 |
| 본문 | 자막/본문 전체를 offset 0~14,000자까지 읽고 반영 |

조회수 10만 기준을 충족해 인용 대상으로 삼았습니다. 다만 영상은 해설 영상이고, 아래 항목은 리포지토리 원문과 수치가 어긋납니다. 본문은 원문 실측을 따르고 차이는 여기에 모읍니다.

| 영상의 주장 | 리포지토리 실측(v0.15.51) | 판정 |
|---|---|---|
| 플레이북 23개 | 22개 (`skills/poteto-mode/playbooks/*.md` 22개, README 표도 22개) | 영상 수치가 다름 |
| 작업 스킬 32개 | 원칙 24개를 뺀 나머지 36개(라우터 `poteto-mode`, `poteto-help` 포함) | 영상 수치가 다름 |
| 원칙 24개 | 24개 | 일치 |
| 서브에이전트 2개 | `poteto-agent`, `comment-sicko` 2개 | 일치 |
| 전체 3만 단어 / 라우터+플레이북 1만 7천 단어 | 스킬 마크다운 전체 49,314단어, 라우터(1,719) + 플레이북(8,142) = 9,861단어 | 차이 큼(버전·계수 방식 차이로 보이나 확인 불가) |
| 기본값: 코드 작성은 Grok, 판단·글쓰기는 Opus 5.5 | 공식 README는 코드 위임·글쓰기·판단 모두 Opus 5.5 xhigh, 패널은 fable 5.2 / opus 5.5 / gemini 4 neon. Grok 기본값을 쓰는 포팅(kyeshmz 미러 README)도 존재 | 시점·배포본에 따라 다름 |
| 클로드 코드 공식 설치 경로가 10월 16일 추가 | README에 Claude Code 설치 절차와 어댑터 문서가 있음. 추가된 날짜 자체는 확인 불가 | 부분 확인 |

> "23개"의 출처로 추정되는 흔적: `kyeshmz/opencode-pstack`의 README는 `orchestrate` 플레이북을 포함해 23개라고 적고 있으나, 같은 리포지토리의 playbooks 폴더에는 22개만 있습니다(README 오버레이가 낡음). 23개는 현재 어느 배포본에도 실물이 없습니다. `[추정]`

---

# 1부. pstack 개요와 철학

## 1.1 만든 사람: Lauren Tan (poteto)

- 경력: Meta(React 팀, React Compiler 빌드·유지) → Netflix → Cursor. 현재는 Cursor가 SpaceX에 인수된 뒤 SpaceX AI 소속입니다. 본인 글 기준 "수백만 줄의 코드". 출처: [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)(1차), [Lauren Tan LinkedIn, 2026-05-27](https://www.linkedin.com/posts/laurenelizabethtan_cursor-pstack-the-skills-behind-10000-activity-7465439429042737152-ADbv)(1차), [Matt Pocock 인터뷰, 2026-09-30](https://developerstv.com/video/oaby01jrh3n7s7p)(1차 인터뷰, 31.4만 회).
- 탄생 배경: Cursor 입사 전 개인 프로젝트(`poteto/potato-noodle`)에서 이미 스킬 묶음을 만들고 있었고, Cursor에서 에이전트 윈도우 성능 작업을 하며 "내가 에이전트와 결과물 사이에서 대신 확인해 주는 역할을 하고 있다"는 문제의식이 생겼습니다. 그래서 에이전트가 스스로 결과를 보고 반복할 수 있게 하는 검증(verification) 스킬을 첫 번째로 만들었습니다. 인터뷰 원문: "the single most important skill that should be in your toolkit is verification".
- 공개 경위: 2026-05-27 "우리 엔지니어링 팀이 지난주 내 커서 스킬을 1만 번 썼다. 그래서 오픈소스로 낸다"는 글. 같은 취지의 PR이 `cursor/plugins` #73("adds pstack, a new plugin by @poteto"). `[1차]`
- 규모 주장은 자기 보고입니다. "한 달에 2,000~2,500개 PR을 프로덕션에 냈다"는 수치는 본인 게시물과 인터뷰에서 나온 값이고, 인터뷰 진행자도 "2,500 PR"을 인용합니다. 3자 해설([bsbarkur 정리](https://bsbarkur.github.io/explainers/poteto-pstack/))은 "그중 다수가 유지보수·코드베이스 정리였고, 독립 감사된 수치가 아니다"라고 명시합니다. `[2차]` 마케팅 문구로 쓰면 안 됩니다.
- 소속 변화(사실 확인): Cursor는 2026-04 SpaceX와 파트너십 및 인수 옵션 계약 → 2026-06-16 합병 계약 → 2026-08-14 합병 완료(약 600억 달러). 출처: [Cursor 공식 블로그](https://cursor.com/blog/joining-spacex)(1차), [SpaceX 8-K/SEC](https://www.sec.gov/Archives/edgar/data/1181412/000162828026056945/spcx-20260814.htm)(1차), [Bloomberg Law](https://news.bloomberglaw.com/mergers-and-acquisitions/spacex-completes-its-60-billion-cursor-acquisition), [The Verge](https://www.theverge.com/ai-artificial-intelligence/980274/cursor-is-officially-part-of-spacex). 영상이 말한 "6월 계약, 8월 인수 완료"와 일치합니다.

## 1.2 철학: 왜 만들었나

원저자의 문장이 설계 의도를 가장 직접적으로 보여줍니다.

> "AI가 slop 코드를 너무 많이 쓴다는 인식이 커지고 있다. 나도 동의한다. 스무 명의 slop 아티스트 팀처럼 배포하고 싶지 않다. 품질 없는 처리량은 내가 바라는 목표가 아니다. 빨리 가고 싶으면 먼저 깊이 가라." — [README](https://github.com/cursor/plugins/blob/main/pstack/README.md)

이 문장은 설계 원칙 다섯 개로 구체화됩니다.

1. 적게, 더 좋게. "목표는 LOC 최대화가 아니라 정반대다. pstack은 더 적지만 더 높은 품질의 코드를 쓰게 돕는다."
2. 두려움 없는 병렬성(fearless parallelism). "에이전트 하나를 깊이 파고들어 검증 가능한 코드를 쓴다고 믿을 수 있을 때, 비로소 자신 있게 병렬화할 수 있다." 검증되지 않는 에이전트 100개는 쓰레기를 100배로 만든다는 것이 전제입니다. `[1차 인터뷰]`
3. 계획을 믿지 않는다. "최고의 명세서는 코드다." 그래서 pstack에는 기획(planning) 스킬이 없습니다. 계획이 필요하면 설계가 끝난 뒤 `multi-phase plan` 플레이북으로 씁니다.
4. 모델은 골라 쓴다. "모든 프론티어 모델에는 강점과 약점이 있다. 어떤 모델이든 pstack과 함께 써라. 실제로 많은 스킬이 멀티 모델 워크플로우를 쓴다." `arena`, `interrogate`가 이것입니다.
5. 규칙은 문장이 아니라 구조로. `principle-encode-lessons-in-structure`의 규칙: "같은 지시를 두 번째 쓰고 있다면, 글로 더 쓰지 말고 린트·메타데이터 플래그·런타임 체크·스크립트로 만들어라."

## 1.3 gstack과의 차이

영상이 정리한 대비는 원문 구조와 모순되지 않아 인용할 만합니다(영상 5~6분 구간). 아래 표의 "gstack" 열은 영상 요약, "pstack" 열은 리포지토리 실측입니다.

| 축 | gstack (Garry Tan / YC) | pstack (Lauren Tan) |
|---|---|---|
| 흉내내는 대상 | 가상의 회사 — CEO, 엔지니어링 매니저, 디자이너, QA 리드, 보안 책임자를 번갈아 씌움 | 시니어 코딩 장인 한 명의 작업 습관 |
| 작업 분할 기준 | "누가 보는가"(역할·페르소나) | "무슨 일인가"(버그/기능/리팩터링/성능…) + 모든 레시피 끝의 "이거 진짜 된다는 증거 있어?" |
| 산출물 성격 | 기획·아이디어 단계의 다각도 리뷰 | 코드 품질: 재현→원인→수정→실증 루프 |
| 이름 | "G + stack" | "P(poteto) + stack" — 영상은 gstack에 대한 오마주로 읽음 |
| 저자 포지션 | YC 대표(CEO) | "나는 사장도 CEO도 아니다" (README 첫 문장) — 영상은 이를 gstack에 대한 견제로 해석 `[영상/추정]` |

영상의 실사용 평가도 함께 적어 둡니다. "gstack을 코딩에 돌려보면 역할 이름은 그럴듯한데 결국 같은 모델에 역할만 바꿔 씌우는 것이라 코딩 품질에서 잡아주는 힘이 크지 않았다" `[영상, 저자 주관]`. pstack 쪽 비판도 원저자와 영상 양쪽에서 나옵니다(2.8절).

## 1.4 전체 아키텍처 (실측)

```
pstack/                                  ← 폴더 하나. 플러그인 = 마크다운 + 스크립트 몇 개
├── README.md                            ← 원저자의 선언문 + 전체 색인
├── plugin.json / .cursor-plugin/plugin.json   ← v0.15.51, MIT, author: Lauren Tan
├── skills/            (60개 폴더)
│   ├── poteto-mode/   ← 라우터(진입점). 이 안에 playbooks/ 22개
│   ├── principle-*/   ← 원칙 24개 (각 1개 원칙 = 1개 스킬)
│   └── 그 외 35개     ← 작업용 스킬 (how, why, arena, swarm, interrogate, tdd, unslop…)
├── agents/            ← 서브에이전트 2개: poteto-agent, comment-sicko
├── docs/guide/        ← 10장짜리 공식 가이드(설치→이해→설계→구현→검증→야간실행→원칙→커스터마이즈→함정)
├── docs/harness/      ← Claude Code 어댑터 문서
└── automations/benny/ ← 잠들어 있는(dormant) Slack 이슈 자동화 팩 — Cursor 전용
```

| 구성 요소 | 개수 | 역할 | 근거 |
|---|---|---|---|
| 라우터 | 1 (`poteto-mode`) | 작업을 플레이북에 매칭, 단계 복사, 스킬 라우팅, 답변 규칙 강제 | `skills/poteto-mode/SKILL.md` |
| 플레이북 | 22 | 작업 유형별 레시피(단계 목록) | `skills/poteto-mode/playbooks/` |
| 원칙 | 24 | 한 줄 규칙 + 판단 기준. "적용"이 아니라 "조향(steering)"용 어휘 | `skills/principle-*/SKILL.md` |
| 작업 스킬 | 35 (+라우터 = 36) | 상황별 도구 | `skills/*` |
| 서브에이전트 | 2 | `poteto-agent`(코드 작성 위임), `comment-sicko`(주석 혐오 리뷰어) | `agents/` |
| 자동화 팩 | 1 (benny) | Slack 이슈 트리아지→재현→수정. Cursor Automations 전용, 기본 비활성 | `automations/benny/` |

실체는 마크다운입니다. `skills/` 아래 마크다운 전체(60개 스킬 본문 + 참조 문서)가 약 49,314단어(공백 기준, 실측), 라우터+플레이북이 약 9,861단어입니다. 모델을 바꾸지도, 프로그램을 설치하지도 않습니다. `[실측]`

## 1.5 스킬은 잠겨 있다 — 라우터가 없으면 아무 일도 일어나지 않는 이유

- 스킬 60개 중 59개에 `disable-model-invocation: true`가 붙어 있습니다(예외는 `setup-pstack` 하나). 이 플래그는 모델이 키워드만 보고 스스로 스킬을 끌어오는 것을 막습니다. "리팩터링"이라는 단어가 나왔다고 리팩터링 원칙이 엉뚱한 작업에 로드되면 안 되기 때문입니다.
- 그래서 `/poteto-mode` 없이 설치만 한 pstack은 호출되지 않는 스킬 모음입니다. 라우터가 작업 유형을 지정하기 전에는 잠긴 스킬이 로드되지 않습니다. `[frontmatter 실측]`
- 라우팅을 켜는 방법은 런타임마다 다릅니다(부트 훅, 확장, 플러그인). 3부에서 다룹니다.

## 1.6 라우터가 실제로 강제하는 것

`skills/poteto-mode/SKILL.md` 원문에서 확인한, 다른 스킬 묶음과 구별되는 장치들입니다.

**(1) Non-negotiables — 첫 메시지 규칙**

- 첫 메시지에서 사용자의 목표와 "그 목표를 만족하는 가장 작은 변경"을 먼저 복창하고 진행합니다.
- 모든 서브에이전트 브리핑, PR의 `## Why`, 최종 보고서는 목표 문장으로 시작합니다.

**(2) 단계 누락 방지**

- 플레이북 단계를 할 일 목록에 글자 그대로(verbatim) 복사합니다.
- 건너뛰는 단계도 삭제하지 않고 이유를 적습니다. 에이전트가 귀찮은 단계, 특히 검증을 조용히 빼먹기 어렵게 만드는 장치입니다. `[영상]`

**(3) 자율성 경계 (`## Autonomy`)**

- "그냥 해라": 모든 MCP 도구 사용, 되돌릴 수 있는 일, 외부 행동(팀 채팅, 티켓 갱신, eval 실행)은 묻지 않고 진행합니다.
- "항상 멈춰라": 되돌릴 수 없는 쓰기 — 공유 브랜치 강제 푸시, 배포, 데이터 삭제, 고객 메시지.
- 세션 오버라이드: "멈추지 마" / "자고 올게" / "끝까지 돌려" / "완전 자율"이면 계속 진행합니다.
- "아니오는 유효한 답": 동의가 기본값이 아닙니다. 추천은 판단이지 검증이 아니며, 아부보다 솔직함을 우선합니다. `[1차]`

**(4) 답변 규칙**

- "짧은 평서문. 긴 대시(—) 금지, 콜론을 접속사로 쓰지 말 것. 사용자에게 달라지는 것부터."
- 모든 주장에 라벨을 붙입니다: measured(측정함) / inferred(추론함) / guess(추측함).
- "실행할 수 있는 확인을 사람에게 떠넘기지 말 것."
- 결과적으로 보고서에서 "아마 이게 원인입니다"와 "로그로 확인한 원인입니다"가 구분됩니다. `[1차 + 영상]`

**(5) 모델 라우팅**

- 역할별 모델: 코드·글쓰기·판단 `opus 5.5 xhigh`, 단순 기계적 수정 `opus 5.5 high`, 다각도 리뷰 패널은 벤더가 다른 3개 모델(fable 5.2 / opus 5.5 / gemini 4 neon). 어떤 역할도 xhigh 위로는 올리지 않습니다.
- `fable 5.2`는 예외적으로만: 사용자가 그 작업에 직접 지명했거나, 같은 브리프로 opus 5.5 xhigh가 두 번 실패했을 때. "난이도만으로는 자격이 없다."
- 이 표는 `/setup-pstack`이 쓰는 사용자 시트로 덮어쓸 수 있습니다.

---

# 2부. 상세 매뉴얼과 사용법

## 2.1 설치 (원본: Cursor / Claude Code)

```bash
# Cursor
/add-plugin pstack

# Claude Code
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

- Claude Code는 서드파티 마켓플레이스의 자동 업데이트를 꺼 두므로, 켜려면 `/plugin` → Marketplaces → `cursor-plugins` → Enable auto-update. 수동 갱신은 `claude plugin update pstack@cursor-plugins`.
- Claude Code는 플러그인 명령에 접두사를 붙입니다. `/poteto-mode` → `/pstack:poteto-mode`. 나머지 이름 매핑은 `docs/harness/claude-code.md`.
- Claude Code에서 `/pstack:setup-pstack`은 모델 선택을 `~/.claude/rules/pstack-models.md`에 씁니다. bugbot·automations 같은 Cursor 전용 기능이 필요한 단계는 한 줄 메모를 남기고 건너뜁니다.
  - 원문 내 불일치: README는 위 경로(`rules/`)를, `setup-pstack` 스킬과 포팅의 런타임 표는 `<config>/pstack-models.md`(=`~/.claude/pstack-models.md`)에 `CLAUDE.md`의 `@` 포함 줄로 로드하는 방식을 적고 있습니다. 실제 파일 위치를 확인할 때는 두 곳을 다 보십시오.
- 같은 폴더를 Claude Code용으로 생성한 사본이 리포 루트의 `harness/pstack/`에 있고, CI가 이 사본이 낡으면 실패합니다(유지보수자용 정보).

출처: [README#install](https://github.com/cursor/plugins/blob/main/pstack/README.md)

## 2.2 초기 설정: `/setup-pstack`

설정은 명령 하나와 짧은 대화로 끝납니다. 이 스킬은 지금 런타임에서 실제로 쓸 수 있는 모델만 열거해 역할별로 물어보고, 작은 설정 파일 한 장을 씁니다.

**역할(role) 목록 — 시트에 들어가는 줄** (아래는 스킬에 박힌 일반 템플릿입니다. 실제 시트에는 그 런타임이 열거한 모델 ID가 들어가며, Copilot·OpenCode에서는 Claude 패밀리 이름이 아니라 계정이 노출하는 모델 ID가 쓰입니다.)

```markdown
feature, refactoring: sonnet
bug-fix: opus
perf-issue: opus
hillclimb: opus
judgment and prose: opus
strongest judgment: fable
arena runners: opus, fable, sonnet, haiku
arena cross-judge pool: opus, fable, sonnet, haiku
swarm workers: opus
interrogate reviewers: opus, fable, sonnet, haiku
thermos reviewers: opus
no-comments reviewer: opus

default effort: session
session hook: on
```

**규칙**

- 패널 역할(`arena runners`, `interrogate reviewers`)의 값은 리스트이고, 항목 하나당 서브에이전트 하나가 돕니다. 리스트 길이가 곧 패널 크기입니다.
- `inherit-parent` 또는 `auto`는 모델 필드를 생략해 부모 세션 모델을 상속한다는 뜻입니다. 모델 슬러그가 아닙니다.
- 추론 강도(effort)는 `low / medium / high / xhigh / max / session` 중 하나이며, 역할 값 뒤에 `@xhigh`처럼 붙입니다.
- 줄을 지우면 그 역할은 스킬 기본값으로 돌아갑니다. 재실행은 시트를 통째로 덮어써서 멱등합니다.
- `session hook: off`는 라우팅 훅을 끄고 `/poteto-mode`를 직접 부를 때만 쓰겠다는 뜻입니다.

**설정 마지막에 두 번 제안(한 번만 묻고, 아니면 넘어감)**

1. `/create-verification-skill` — 프로젝트에서 앱을 실제로 띄워 조작하고 증거를 남기는 스킬을 만듭니다. 공식 가이드의 조언: "pstack이 처음이라면 예스. 자기 일을 스스로 확인할 수 있는 에이전트는 통과할 때까지 계속하고, 못 하는 에이전트는 모든 결과를 사람에게 되돌린다. 이 가이드 전체에서 검증 스킬이 투자 대비 효과가 가장 크다."
2. `/create-formal-verification-skill` — 동시성·재시도·상태기계·파서처럼 테스트가 닿기 어려운 곳에 TLA+/Lean/Kani 같은 도구로 속성 하나를 증명합니다. 해당 코드가 없으면 아니오.

**비용 통제(공식 가이드의 조언)**: 더 작은 추론 예산, 더 싼 모델(강한 모델은 메인 채팅에, 코드 역할엔 빠른 모델), `auto` 상속, 패널 리스트 축소, 그리고 "엄격함이 필요한 일에만 `/poteto-mode`를 아껴 쓸 것 — 작고 자명한 수정에는 쓰지 말 것."

## 2.3 `/poteto-mode` 작동 방식

호출하면 세 가지를 합니다(README 원문).

1. 요청을 플레이북 하나에 매칭하고, 그 플레이북의 단계를 할 일 목록 첫 항목들로 글자 그대로 복사합니다.
2. 그 단계가 발동할 때 다른 스킬로 라우팅합니다.
3. 답변 규칙(unslop, 소비자/유지보수자 프레이밍)을 적용해 씁니다.

```
사용자 프롬프트
   └→ poteto-mode
        ├ 원칙 인덱스(24개) 읽기
        ├ 작업 매칭 ─┬ 읽기 전용 질문      → Investigation
        │             ├ 결함               → Bug fix
        │             ├ 새 동작           → Feature
        │             ├ 구조만 변경       → Refactoring
        │             ├ 측정된 느림       → Perf issue
        │             └ 대규모/무매칭      → figure-it-out
        ├ 각 단계에서 how / why / architect / arena / swarm / interrogate / tdd / no-comments 호출
        └ 검증 증거 첨부 → PR
```

**대화에 계속 유지하려면**: `/` 메뉴에서 `poteto-mode`를 고르고 Option+Enter(Mac) / Alt+Enter(Windows). 커스텀 모드가 되어 매 턴 유지됩니다. 그냥 Enter는 한 메시지에만 붙습니다. Cursor의 `/loop`와 조합하면 여러 시간 동안 엄격함을 유지한 채 돌릴 수 있습니다. (Cursor 전용. OpenCode/Copilot에는 `/loop`가 없고 대체 수단이 다릅니다 — 3.5절)

**플레이북 22종 전체 표** (원문 README 표를 번역·정리)

| 플레이북 | 언제 |
|---|---|
| investigation | 읽기 전용 질문. "X는 어떻게 동작해? Y는 왜 이렇게 만들었어? 확실해?" |
| bug fix | 결함 재현 → 근본 원인 → 런타임 증거와 함께 수정 |
| perf | 측정된 느림을 추적해 베이스라인 대비 개선 |
| hillclimb | 지표 하나를 목표까지 과학적으로 개선. 가설→전후 측정→채택된 승리마다 커밋 1개 |
| runtime forensics | 살아 있는 증상(누수, idle CPU 스핀, 글리치)을 계측으로 진단 |
| trace forensics | 캡처된 프로파일(cpuprofile, trace, spindump, heap snapshot) 진단 |
| feature | 새 동작/변경. 먼저 데이터 모양을 명명하고 구현 |
| refactoring | 동작 보존하며 구조 변경 |
| prototype | 결정을 싸게 내리기 위한 버리는 스케치 (UI/알고리즘/타이밍) |
| visual parity | 두 구현의 픽셀 단위 UI 동일성 |
| authoring a skill | SKILL.md 작성·수정 |
| eval | 스킬/프롬프트 변경이 에이전트 행동에 미치는 영향 측정(블라인드) |
| babysit | PR 또는 스택을 merge-ready까지: 충돌 → 리뷰 스레드 → CI |
| shipping | 초록 스택을 독립 검증한 뒤 아래에서부터 연속 구간만 착지 |
| autonomous run | 긴 작업을 멈추지 않고 완주 |
| autopilot-full | 독립 PR들을 머지까지. PR마다 오너 1명, 코드 준비된 head마다 swarm 검증 |
| autopilot-stack | autopilot-full에서 머지만 제외. 사람이 리뷰·착지 |
| session pickup | 이전 에이전트의 진행 중 작업을 인계받기 |
| pause safely | 진행 중 작업을 깨끗하게 중단(재개 가능하게) |
| multi-phase plan | 여러 단계/스택 PR에 걸친 작업 |
| worktree cleanup | 머지·방치된 워크트리와 오래된 iOS 시뮬레이터 정리(안전 게이트) |
| opening a pr | 작은 순서 커밋들로 ready PR 열기(다른 모든 플레이북 끝에서 호출) |

**프롬프트에 넣을 5요소** (공식 가이드 02장): 목표 / 합격·불합격이 갈리는 완료 조건 / 보고 싶은 증거(실제 명령 출력, 영상, 저장된 값, 전후 수치) / 이미 아는 것(증상, 재현 절차, 로그 한 줄) / 실제 제약("먼저 재현", "코드는 아직 건드리지 마", "동작 변경 0").

```
/poteto-mode the csv export drops its last row since yesterday's deploy.
failing job id is 4812. repro first, then fix.
done means the 60k-row fixture exports every row. show me the row counts before and after.
```

**넣지 말 것**: ① 어떻게(수단은 에이전트에게 맡김) ② 원인에 대한 내 추측(먼저 에이전트가 문제를 자기 말로 복창하게 하고, 그다음 공유) ③ 스킬 목록 나열("use /architect then /arena…") — 플레이북이 이미 순서를 정해 두었고, 손으로 쓴 순서는 보통 단계를 재배열하거나 빠뜨립니다.

## 2.4 실전 흐름: 0→1이 아니라 1→N

공식 가이드와 영상이 같은 결론입니다. pstack에는 "앱을 처음부터 만들어 줘" 플레이북이 없습니다. 첫 뼈대는 평소처럼 만들고, 그다음부터 씁니다. 순서는 다음과 같습니다(영상 4단계 타임라인 + 가이드 대응). 실제로 이 순서를 돌린 화면은 2.9절 (1)(6)(8)에 정리했습니다.

**① 시안 비교 → `prototype` 플레이북**

"투두 목록 화면을 카드형·리스트형·칸형 세 가지로 만들어 비교하고 싶어" → 프로토타입 플레이북 선택.

- 먼저 이 시안으로 무엇을 결정할지 정합니다. 결정할 게 없으면 시안을 만들지 않습니다.
- 실제 소스와 분리된 임시 폴더에, 테스트 없이, 순수 HTML로 대충 만듭니다.
- 세 시안을 버튼 하나로 전환되게 한 화면에 묶고, 각각 스크린샷을 찍어 장단점과 추천안을 냅니다.
- "이 코드는 버리는 겁니다"를 명시합니다.
- 여기서만 원칙이 뒤집힙니다. 평소엔 코드 품질에 깐깐하지만, 시안 단계에선 품질보다 싸고 빠른 결정을 우선합니다. 목적이 코드가 아니라 결정이기 때문입니다. `[영상 + 가이드 04장]`

**② `create-verification-skill` — 영상이 가장 중요한 스킬로 꼽은 단계**

- 테스터에게 주는 인수인계 문서를 만드는 스킬입니다. 사람을 인터뷰하지 않고 저장소를 인터뷰해서 ① 앱을 어떻게 띄우는지 ② 띄워졌는지 어떻게 아는지 ③ 어디를 누르는지 ④ 무엇을 캡처해 보고하는지 ⑤ 끝나면 어떻게 정리하는지(`Launch / Doctor / Drive / Evidence / Cleanup` + `Helpers`)를 뽑아 `.cursor/skills/verify-<app>/`에 씁니다. 여기에 기능 지도(feature map) `features/`를 붙입니다(이 저장소의 실제 버튼 이름, 실제 명령으로).
- 넘기기 전에 한 바퀴 직접 돌려 증명합니다. 원문: "한 번도 실행 안 된 스킬은 초안이지 결과물이 아니다."
- 차이 구분이 중요합니다. E2E 테스트는 "이미 되던 게 안 깨졌나"를 보고, 검증 스킬은 "방금 만든 게 진짜 되나"를 AI가 직접 확인합니다. Playwright 테스트가 이미 있으면 그걸 가져다 씁니다. `[영상 + 가이드 06장]`
- 유지보수는 `/maintain-verification-skill`(하루 1회 권장, 자동화로 걸어 두기). 결과는 `clean / changed(검증 스킬 디렉터리 안의 교정 PR 1개) / blocked` 중 하나이고, 제품 코드는 건드리지 않습니다.

**③ 기능 추가 → `feature` 플레이북 (+ `how`, `architect`)**

- "할 일에 마감일을 넣고 지난 건 빨강으로. 새로고침에도 유지되는지 확인해"
- `how`로 지금 저장·렌더가 어떻게 되는지 파악하고 `architect`로 데이터 모양부터 확정합니다.
- 여기서 `principle-model-the-domain`이 작동합니다. "완료"와 "기한 지남"을 각각 참/거짓 플래그로 붙이면 "완료인데 기한 지남"이라는 불가능한 조합이 생깁니다. 그래서 상태는 열림/완료로 두고, 기한 경과는 날짜로 계산합니다. `[영상 + 원칙 원문]`
- 병렬 분할 가능성을 점검합니다. 투두앱 정도면 파일 2개라 나눌 필요가 없습니다. 그래도 항목을 지우지 않고 이유를 적어 남깁니다.
- 코드는 서브에이전트가 쓰고, 메인은 결과를 검토합니다.

**④ 버그 수정 → `bug fix` 플레이북 (6단계 원문)**

1. 내가 직접 재현합니다(계측 프로토콜이 "사용자에게 재현을 부탁하라"고 해도, 제어면이 닿는 데까지 먼저 밀고, 못 닿는 구체적 이유가 있을 때만 묻습니다). 안 되면 트리거를 합성·조건을 좁혀서라도 터뜨립니다.
2. 이분 탐색으로 원인을 좁힙니다. 가설을 만들고 하나씩 제거합니다. 서브시스템 추적과 `why`(회귀 이력)로 가설을 심고, 상태가 불명확하면 계측을 추가해 실행 중에 읽습니다. 추측하지 않습니다.
3. 수정 계획을 세웁니다. 함수 경계를 넘으면 `architect` 먼저. 구현은 서브에이전트에 위임합니다(bug-fix 역할 모델).
4. 같은 면에서 검증합니다. 원래 재현이 이제 통과해야 합니다. "inconclusive"나 다른 면에서의 통과는 통과가 아닙니다.
5. 실패하는 재현이 수정보다 먼저 git 히스토리에 남도록 커밋을 배열합니다. (`tdd` 스킬: 싼 로컬 테스트 경로가 있을 때만)
6. `opening a pr`을 실행합니다.

- 보고 형식: 무엇이 깨졌는지, 근본 원인, 수정, 어떻게 검증했는지 + 실패→통과 재현 출력을 그대로 붙여넣기.
- 금기(원문): "혹시 도움이 될까 봐 넣는 이중 안전장치는 가설이지 수정이 아니다. 배포하지 않는다." 증거가 가설을 반박하면 그 가설이 유발한 변경을 되돌립니다. `[영상 + bug-fix.md]`

**⑤ 리팩터링 → `refactoring` 플레이북**

- 동작을 완전히 못 박는 테스트(추가·체크·삭제·마감일 시나리오)를 먼저 씁니다. `principle-subtract-before-you-add`로 안 쓰는 코드부터 지우고, 작은 단계로 옮기며 매번 테스트합니다. 마지막에 "읽기 쉬워졌나"를 따지고, 아니면 되돌립니다. "리팩터링했는데 코드가 더 안 읽히면 그건 리팩터링이 아니라 코드를 옮긴 것."

**⑥ 국소 질문 → `blast-radius`**

작아 보이는 변경이 어디까지 영향을 주는지 찾고, "그래서 안전하다"는 근거 하나를 실제 코드를 돌려 증명합니다(주장이 아니라 실행).

**⑦ PR**

`opening-a-pr`이 워크트리에서 작업을 작은 착지 가능 커밋으로 리베이스하고, diff를 정리하고(`/deslop`), 1분 브리핑 형식 본문(왜 바꿨나 / 무엇을 바꿨나 / 무엇을 일부러 안 했나 / 무엇을 깨뜨릴 수 있나 / 어떻게 검증했나)을 쓰고 ready로 엽니다.

## 2.5 핵심 스킬 카탈로그 (실제 존재하는 36개 중 실전 빈도순)

| 스킬 | 한 줄 정의 (원문 요약) | 비고 |
|---|---|---|
| `/poteto-mode` | 비자명한 모든 작업의 기본 진입점(라우터) | |
| `/how` | 서브시스템이 어떻게 동작하는지. 시니어가 온보딩하듯 런타임 흐름·핵심 타입·비직관 지점. 읽기 전용 서브에이전트 1개 | |
| `/why` | 왜 이렇게 만들었는지. 코드가 아니라 기록(커밋·PR 논의)에서 답하고, 저자가 쓴 것을 인용하며, 자기 추론은 추론으로 표시하고, 기록이 답하지 못하는 것을 명시 | "아무도 이유를 안 써놨다"도 답 |
| `/architect` | 함수 경계를 넘는 코드 전에 호출자 사용법·타입·모듈 모양을 확정. 서로 다른 두 가지 형태를 스케치해 하나를 고름 | 큰/논쟁적 설계는 내부적으로 `arena` |
| `/arena` | 같은 브리프로 N개 병렬 시도 → 다른 벤더 심판이 루브릭 채점 → 기준안 선택 + 진 것들의 좋은 부분 이식 + 검증 | 패널 크기 = 설정 리스트 길이 |
| `/swarm` | 다른 슬라이스/레이스 N개 병렬 → `PASS/ISSUES/BLOCKED` 집계 보고 1개 | `arena`와 용도 구분 |
| `/interrogate` | diff와 의도를 적대자들에게 주고 실제로 돌려서 깨보게 함. 재실행으로 증명된 발견만 남기고, 버린 것과 이유를 나열 | 리뷰어가 작성자가 아님 |
| `/tdd` | 실패하는 가장 작은 테스트 → 수정 → 재실행. 비싼 테스트면 솔직히 말하고 실행 가능한 대체 확인 사용 | |
| `/unslop` | 글에서 AI 티 제거(이모지·과장·상투구 등) | 답변·PR 본문에도 적용 |
| `/deslop` | pstack에 없음. `cursor-team-kit` 플러그인 소속. 없으면 같은 결과를 말로 요청 | |
| `/no-comments` | 리뷰 전에 주석 제거. `comment-sicko` 서브에이전트가 읽기 전용으로 검토, 남길 것만 남김. "이 제약 때문에 이렇게 했다"는 주장은 타입/테스트/린트로 인코딩 제안 | 작성자가 자기 주석을 지키는 것 방지 |
| `/create-verification-skill` | 앱을 사용자처럼 구동·확인하는 프로젝트 로컬 스킬 + 기능 지도 생성, 넘기기 전 1회 자기 증명 | 효과가 가장 큰 스킬 |
| `/maintain-verification-skill` | 기능 지도가 앱과 어긋났을 때. 소스 웨이브 + 라이브 1패스, 증명된 교정 PR 최대 1개 | |
| `/create-formal-verification-skill` | 테스트가 못 닿는 속성 1개를 TLA+/Lean/Kani 등으로 증명 + 재검사 스킬 생성. 일부러 깨뜨린 변형에서 실패하는 것까지 보여줌 | |
| `/maintain-formal-verification-skill` | 검증 대상 코드가 바뀐 뒤 모델/하네스/속성 갱신, 실패가 검증 드리프트인지 실제 버그인지 판정 | |
| `/statechart` | TLA+ 모델/Lean 증명을 mermaid 상태도로 그려, 규칙 위반·미증명 지점과 최단 경로 표시 | 비개발자 설득용 |
| `/benchmark-checklist` | 측정한 숫자를 신뢰·보고·행동하기 전에 7개 질문으로 심사(한계, 튜닝, 물리한계, 오류, 재현·중앙값·범위, 종단 영향, 측정 구간 안에서 실제로 일이 일어났나) | |
| `/blast-radius` | 작아 보이는 변경의 폭발 반경 + "안전한 이유" 하나를 실행으로 증명 | |
| `/show-me-your-work` | 결정 기록을 TSV로 남김(시간/단계/결정/이유/증거 포인터/결과). 기본은 커밋 안 함 | 야간 실행의 핵심 |
| `/ketchup` | 마지막 메시지 이후 바뀐 것 + 나를 기다리는 결정 목록(각 항목의 추천·증거·위험) | 읽기 전용 |
| `/ketchup-video` | 위를 짧은 자막 슬라이드 영상으로 | |
| `/recall` | 최근 대화 + 공유 기록에서 현재 상태 브리프 재구성 | |
| `/teach` | `how`+`why`를 엮어 도해 중심으로 이해시키기. "이렇게 구현한 이유와 트레이드오프를 설명해 봐"로 에이전트 자기검증 유도 | |
| `/in-your-own-words` | 시작 전에 목표와 문제를 자기 말로 복창 | 오독을 1메시지로 교정 |
| `/sharpen` | 보내기 전에 프롬프트를 더 깊게(크게 말고). 전문가라면 했을 일, 원재료, 방법·도구, 외부 검증을 담아 재작성. 작업은 하지 않음 | |
| `/reframe` | 무엇을 만드는지 이름을 못 붙일 때. 8~12개 전문 용어를 임팩트 순으로, 실제 프로젝트 링크와 함께; 인접 분야 차용 + 유추가 깨지는 지점 명시 | |
| `/figure-it-out` | 맞는 플레이북이 없을 때 엄격·감사가능한 플레이북을 설계 | 대규모/무인 작업의 기본 경로 |
| `/reflect` | 이번 세션의 교훈을 스킬 수정으로. Accepted/Rejected/Backlog로 분류, 승인 전엔 변경 없음 | |
| `/correct` | 반복되는 실수를 가장 강한 층에서 고침: 아키텍처 → 타입/린트/CI → 테스트 → 문서(마지막). 규칙과 그것을 강제하는 것의 표를 유지 | 1.2절 원칙 5 |
| `/no-prose` | 에이전트용 마크다운 비만 제거. 강제 가능한 주장은 코드·타입·린트·테스트로 바꾸고, 남은 산문은 블라인드 ablation 통과분만 유지 | |
| `/automate-me` | 내 최근 대화 기록에서 내 이름의 `-mode` 스킬 초안 생성(예: `flip-mode`) | "결국 목표는 포테토 모드가 아니라 내 모드" |
| `/bro` | 마지막 메시지를 전문용어 없이 사람 말로 다시 | |
| `/technical-writing` | 문서/RFC/README/PR/커밋 메시지의 계층 표준(Diátaxis + Google 스타일 + STE + Global English) | |
| `/typescript-best-practices` | 타입 원칙을 문법으로 구체화. 자동 로드 안 됨(직접 호출) | |
| `/make-bot-ui` | 웹훅으로 Grok Bot을 깨우는 페이지/대시보드(Tailscale 노출 포함) | Grok 사용자용 |
| `/poteto-help` | 어떤 스킬/플레이북/원칙이 맞는지. 답 + 보낼 프롬프트 + 출처 링크. 작업은 시작하지 않음 | |

**검증 계열이 6개 안팎**이라는 영상의 표현은 실측으로는 `create-`/`maintain-` × (일반/정형) 4개 + `benchmark-checklist` + `blast-radius`로 대응됩니다.

## 2.6 원칙 24개 — 외우지 말고 "조향 어휘"로

원칙은 호출하는 것이 아니라 이름으로 조향하는 것입니다. 에이전트는 이미 원칙 인덱스를 읽었으므로, 한 마디로 정확히 방향을 바꿉니다. 그리고 답변에서 어떤 원칙이 어떤 결정을 바꿨는지를 반드시 명시해야 합니다(인용만 하고 결정이 없으면 적용하지 않은 것).

| 그룹 | 원칙 | 규칙 |
|---|---|---|
| Core | laziness-protocol | 삭제 쪽으로 편향. 문제를 푸는 가장 작은 변경 |
| Core | foundational-thinking | 로직 전에 핵심 타입·자료구조, 스캐폴드 vs 기능 순서, 동시 액터가 공유하는 것 |
| Core | redesign-from-first-principles | 새 요구를 "처음부터 있던 전제"였던 것처럼 재설계 |
| Core | attack-the-premise | 같은 전제를 공유한 수정이 2번 이상 같은 게이트에서 실패하면, 전제를 적어 직접 검증 |
| Core | subtract-before-you-add | 죽은 무게·중복 검증기·스텁 참조를 먼저 제거 |
| Core | minimize-reader-load | 질문-답 사이 계층 수와 독자 머릿속 숨은 상태를 줄임, 1-호출자 래퍼 접기 |
| Core | outcome-oriented-execution | 명시적 단계 경계가 있는 재작성·마이그레이션. 목표 아키텍처로 수렴, 임시 호환 상태 보존 금지 |
| Core | experience-first | 구현 편의보다 사용자 만족. 거친 기능 여럿보다 다듬은 기능 적게 |
| Core | exhaust-the-design-space | 선례 없는 결정엔 경쟁 프로토타입 2~3개 |
| Core | build-the-lever | 비자명한 모든 작업에서 도구를 만들어라(codemod·스크립트·생성기·스킬). 도구가 리뷰어가 재실행할 수 있는 산출물 |
| Architecture | model-the-domain | 흩어진 조건문 대신 도메인을 구조로(상태기계, 타입 모델, 테이블/레지스트리, 리듀서) |
| Architecture | boundary-discipline | 가드는 시스템 경계(CLI·설정·네트워크·외부 API)에, 내부 타입은 신뢰, 비즈니스 로직은 순수 함수 |
| Architecture | type-system-discipline | 불법 상태를 표현 불가능하게, 의미 있는 원시값 브랜딩, 경계에서 외부 데이터 파싱, 변형 소진 |
| Architecture | make-operations-idempotent | 부분 실패·재시도에도 같은 최종 상태로 수렴 |
| Architecture | migrate-callers-then-delete-legacy-apis | 호출자 마이그레이션과 구 API 삭제를 한 웨이브에 |
| Architecture | separate-before-serializing-shared-state | 공유를 먼저 제거. 하나의 공유 writer가 실제 불변식일 때만 직렬화 |
| Verification | prove-it-works | 완료 선언 전에 실제 산출물로 검증(프록시·자기보고·"컴파일됨" 금지) |
| Verification | fix-root-causes | 증상을 시스템이 처음 어긋난 지점으로 추적. 가드는 그 상태가 정당할 때만 수정 |
| Verification | sequence-verifiable-units | 다단계 작업을 각각 검증 가능한 단위로 쪼개고, 커밋/PR 순서 자체가 리뷰어에게 증명이 되게 |
| Verification | test-behavior-not-implementation | 사용자가 관찰 가능한 것만 단언 |
| Verification | explain-the-number | 숫자를 신뢰하기 전에 무엇이 한계인지, 다른 걸 측정한 건 아닌지 배제 |
| Delegation | guard-the-context-window | 대량은 서브에이전트로, 메인엔 요약만 |
| Delegation | never-block-on-the-human | 되돌릴 수 있는 일은 진행하고 결과를 제시. 확인은 되돌릴 수 없는 행동에만 |
| Meta | encode-lessons-in-structure | 같은 지시를 두 번째 쓰면 린트·플래그·런타임 체크·스크립트로 |

**조향 예시** (가이드 08장)
```
use subtract before you add. delete the obsolete adapters first, then design what's left.
apply prove it works. run the real import flow and show me the written records.
separate before serializing shared state. give each attempt its own worktree, no locks.
i said the goal is to repro. i did not ask for a fix yet.
```

## 2.7 자율 실행: 밤새 돌리기

계약(overnight contract)은 목표, 완료 조건, 권한, 탈출구 네 가지이며 길 필요가 없습니다.

```
/poteto-mode im going to bed. migrate every caller to the new parser in a fresh worktree off <base>.
done means zero old callers, all parser fixtures pass, old api deleted.
keep a decision log. don't ask me before committing.
/loop until done. if you're truly stuck after a few hours, stop and write up why.
```

각 줄의 효력: "자고 올게"=세션 오버라이드(묻지 않고 계속) / "done means…"=매 반복이 실행할 수 있는 체크 / "fresh worktree"=충돌 방지 / "don't ask me before committing"=권한 선답 / `/loop`=Cursor 내장 재기동(플레이북이 이벤트·하트비트로 완료 조건 재확인) / 탈출구=진짜 막혔을 때 이유를 쓰고 멈춤(8시간짜리 목표 재해석보다 낫다).

루프의 한 사이클: 완료 조건 확인 → 가장 작은 정당한 변경 → 실제 산출물로 검증 → 진전 있으면 커밋, 없으면 폐기 → 결정 로그 1행. 정체는 중단이 아니라 피벗입니다.

아침 감사: `/show-me-your-work`로 `decisions.tsv`(시간/단계/결정/이유/증거/결과)를 봅니다. 요약을 내놓기 전에 다른 모델 계열 리뷰어가 기록과 트랜스크립트를 읽고, 답변 끝에 "Attention" 섹션으로 먼저 볼 것을 나열합니다. 빠른 상태 확인은 `/ketchup`.

큐 단위: `autopilot-full`(PR마다 오너 1명, 코드 준비 head마다 신선한 검증 swarm, 오너는 자기 판정으로 머지 못 함) / `autopilot-stack`(머지만 제외, 사람이 착지). "4시간동안 작업해"는 완료 조건이 아닙니다.

이 계약을 실제로 쓴 예는 2.9절 (1) ⑦(자는 동안 맡기기)과 (3)의 야간 요청 문장입니다.

## 2.8 한계와 쓰지 말아야 할 상황

원저자·가이드·영상이 모두 인정하는 것들입니다.

1. 단순한 1줄 수정. "완료 버튼 색을 파란색으로"를 `/poteto-mode`로 돌리면 재현·검증·PR까지 하느라 시간과 토큰이 몇 배 듭니다. 원저자도 "엄격함이 필요할 때 쓰라"고 합니다.
2. 소규모 단독 프로젝트. pstack은 항상 PR을 여는 흐름이고, 혼자 main에 바로 푸시하는 습관과 충돌합니다. "개인 작업에서는 오히려 방해가 될 수 있다."
3. 모델이 좋아질수록 효과 감소. 2026-09-23 커밋 제목이 "오퍼스 5.5에 필요 없는 지식 19개 삭제"입니다. 만든 사람이 직접 덜어내고 있고, 가치 중심이 "일하는 법 가르치기"에서 "순서를 강제하고 증거를 요구하기"로 이동 중입니다. `[영상]`
4. 비용. 두 영상이 서로 다른 사례로 같은 배수를 보여줍니다 — "30분 걸릴 작업이 pstack으로 1시간"(김플립 영상이 인용한 사례), "Fable 5.1 무스킬 30분 → pstack 1시간, 토큰은 훨씬 많이"(Rob Shocks 자기 측정). 대신 전자는 AI의 거짓말을, 후자는 에이전트가 지어낸 세부 3건을 잡아냈다고 각각 보고합니다. `[영상, 개별 사례 — 독립 검증 없음]`
5. 강제가 아니라 선언. "검증 없이는 머지 금지" 같은 규칙도 코드로 막힌 게 아니라 문장입니다. 팀에 이미 정해진 방식이 있다면 `how`, `blast-radius` 같은 것만 골라 쓰는 편이 낫습니다.
6. Cursor 전용 기능 의존. `/loop`, Custom Mode, Cloud subagent, `cursor-team-kit`의 `/deslop`·`control-ui`·`control-cli`, Cursor Projects, Automations. 다른 런타임에서는 대체 수단이 필요하거나 없습니다(3.5절).
7. 계획 스킬 없음. 설계 전 기획 문서를 원하면 다른 도구를 써야 합니다(의도된 설계).

## 2.9 실전 활용 사례 — 검증한 영상 8편에서 확인한 실제 사용

2026-12-10에 유튜브 검색 결과와 영상 페이지에서 조회수를 직접 확인하고, 설명란·챕터·자막으로 실제 다룬 예시를 확인한 영상만 적었습니다. 기준은 요청대로 **한국 영상 5만 회 이상, 해외 영상 20만 회 이상**입니다.

조회수는 확인 시점의 유튜브 표시값(반올림)이고, 정확한 값이 확인된 곳은 병기했습니다. 채택 영상은 모두 Cursor 또는 Claude Code에서 찍혔으므로 OpenCode·Copilot에서는 그대로 재생되지 않습니다(3.5절).

### 2.9.1 채택 영상 (조회수 확인 2026-12-10)

| # | 제목 | 채널 (언어) | 게시일 | 길이 | 조회수 | 유형 | URL |
|---|---|---|---|---|---|---|---|
| 1 | 요즘 자꾸 뜨는 pstack 어설프게 말고 제대로 파헤쳐 보기 | 김플립 - LLM 코딩 (한국어) | 2026-10-23 | 24:22 | 216,828회 (21.7만) | 실습 해설(투두앱 0~7단계) | https://www.youtube.com/watch?v=u2oDdU6z4Bw |
| 2 | AI 코드 슬롭 안 만드는 법 — SpaceX Grok Bot 팀이 PR 1만 개를 내보내고 0.5%만 되돌린 장치들 | AgentOS (한국어) | 2026-11-15 | 22:53 | 303,534회 (30.4만) | 원저자 발표 해설 | https://www.youtube.com/watch?v=ueA116hO_ho |
| 3 | 실제 Cursor 개발에 쓰이는 고품질 코딩 스킬, /Pstack 사용법 | AI학과 민둥이 \| 요즘 AI 사용법 (한국어) | 2026-10-16 | 5:08 | 6.5만회 (64,996회, 12-07 확인) | 사용법 요약 | https://www.youtube.com/watch?v=gAt_rRweR7Q |
| 4 | [한영자막] Cursor 핵심 개발자 Lauren Tan: AI 에이전트를 실전에서 제대로 신뢰하는 법 (xAI GrokBot 워크숍) | Tech Bridge (한국어 자막) | 2026-09-12 | 59:41 | 168,003회 (16.8만) | 워크숍 번역 | https://www.youtube.com/watch?v=jLKQp4SgGr0 |
| 5 | All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | AI Engineer (영어) | 2026-11-14 | 17:32 | 254만회 | 원저자 발표(1차) | https://www.youtube.com/watch?v=O_zcc6Xl12g |
| 6 | Pstack: How a Cursor Engineer Ships Code With AI | Eric Tech (영어) | 2026-10-15 | 14:56 | 50만회 (API 집계 447.8K~452.8K) | 6단계별 스킬 설명 | https://www.youtube.com/watch?v=4wBVuj2an8E |
| 7 | Pocock vs Pstack vs Osmani: Which Skill Pack Wins? | Rob Shocks - Switch Dimension (영어) | 2026-10-07 | 12:54 | 29만회 | 스킬 팩 비교 실측 | https://www.youtube.com/watch?v=sU9MW8Ycq2M |
| 8 | Pstack Is Agent Overkill. Use It Anyway! | Rob Shocks - Switch Dimension (영어) | 2026-09-08 | 12:56 | 21만회 | 실사용 후기(자기 앱 적용) | https://www.youtube.com/watch?v=lUhXa8GiXns |

### 2.9.2 한국 영상에서 확인한 실제 사용

**(1) 김플립 — 투두앱으로 0~7단계 (216,828회, 24:22)**

영상은 기준 버전 pstack 0.15.28(2026-10-18)로, 이미 돌아가는 투두앱에 pstack을 붙이는 장면을 단계별로 보여줍니다. 챕터는 ① 디자인 정하기(Prototype) ② 검증 스킬부터 만들기 ③ 기능 추가(Feature) ④ 버그 수정(Bug fix) ⑤ 구조 정리(Refactoring) ⑥ 스킬 하나만 꺼내 쓰기 ⑦ 자는 동안 맡기기 순입니다.

- ⑥은 실무에서 가장 자주 쓰이는 형태입니다. `/poteto-mode`를 거치지 않고 필요한 스킬 하나만 직접 불러 쓰는 단계로, 라우터가 진입점이지 유일한 입구는 아니라는 것을 보여줍니다.
- ⑦은 "자고 올게"와 완료 조건을 함께 주는 야간 실행입니다(2.7절의 계약과 같은 형태).
- 영상이 직접 붙인 단서: "pstack을 쓰지 말아야 할 때"와 "자동화는 맨 마지막에" 챕터를 따로 두고, 18:41 부근에서 "한 사례에서는 30분 걸린 작업이 피스택으로 한 시간 걸렸는데 대신 AI의 거짓말을 잡아냈다"는 비용 얘기를 꺼냅니다. 이 영상의 수치(플레이북 23, 스킬 32)는 리포지토리 실측(22·36)과 다릅니다(0-1절).

**(2) AgentOS — 원저자 발표의 한국어 해설 (303,534회, 22:53)**

AI Engineer 채널의 원저자 발표(아래 (5))를 한국어로 풀어 주는 영상입니다. 자체 실습은 없고, 발표에 나온 장치를 챕터로 정리합니다: 포테이토 피라미드 다섯 칸, Dune의 제약 두 가지, 주석 99% 금지, 런타임 검증과 기능 지도, 형식 검증과 속성 기반 테스트, "토큰 70%가 검증으로", 릴리스마다 도는 퍼징, "내 코드베이스에 넣을 것".
- 이 흐름을 pstack 스킬 이름으로 옮기면 **`/correct`로 반복 실수를 린트·타입·아키텍처 층에서 막고, `/no-comments`로 주석을 걷어낸 뒤, `/create-verification-skill`로 기능 지도를 만든다**는 순서가 됩니다(매뉴얼의 해석).
- 주의: 발표 숫자는 모두 발표자 팀의 자기 집계입니다. 같은 발표를 다룬 영상끼리도 팀 PR 수가 1만/1.1만/약 2만으로 갈립니다. 숫자보다 장치의 구조를 가져오는 편이 안전합니다. `[영상, 2차 해설]`

**(3) AI학과 민둥이 — 5분 사용법 요약 (64,996회, 5:08)**

짧은 요약이지만 **런타임별 설치 명령을 정리해 보여주는 몇 안 되는 한국 영상**입니다. Cursor는 `/add-plugin pstack` → `/setup-pstack` → 작업 앞에 `/poteto-mode`, Claude Code·Codex는 `michael-denyer/pstack-claude` 포팅을 마켓플레이스로 설치합니다(3.3·3.4절과 같은 경로).
- 영상 속 프롬프트 원문 두 개도 그대로 인용합니다. `repro first, then fix and verify`가 붙은 스크롤 드리프트 버그 요청과, "자는 동안 CI가 흔들려도 머지해 달라"는 야간 요청입니다. 완료 조건을 한 문장으로 붙이는 형태가 핵심입니다.
- 이 영상은 실습이 아니라 요약입니다. 스킬 목록(`how`·`why`, `architect`·`arena`, `no-comments`, 검증, `interrogate`, 스웜, 밤샘)을 훑는 용도로 쓰고, 실제 조작은 (1)·(8)을 보는 편이 낫습니다.

**(4) Tech Bridge — 원저자 워크숍 한영자막 (168,003회, 59:41)**

Lauren Tan이 xAI GrokBot 팀과 진행한 워크숍을 한국어·영어 자막으로 옮긴 영상입니다. 발표가 아니라 대화형 워크숍이라, 스킬을 **어떻게 유지하는지**가 구체적으로 나옵니다.
- 검증 정의: "에이전트가 코드를 실제로 돌리고, CPU 트레이스나 힙 스냅샷을 뜨고, iOS 시뮬레이터를 여는 등 사용자에게 노출되는 방식 그대로 실행해 확인하는 능력." pstack에는 `create-verification-skill`과 `maintain-verification-skill`이 함께 온다는 설명.
- **eval을 "에이전트용 유닛 테스트"로 쓰는 방법**: eval 플레이북이 루브릭을 만들고 서브에이전트를 여러 개 띄우는데, 서브에이전트가 평가받는 중인지 눈치채면 행동을 바꾸므로 디렉터리 이름을 일부러 무해하게 짓는다고 말합니다. 스킬을 수정할 때마다 이 eval을 돌린다는 것이 이 영상에서 가장 실무적인 부분입니다.
- 스킬 유지에는 "취향과 관찰"이 필요하고, 남이 만든 스킬을 그대로 믿지 말라는 경고도 합니다.
- 주의: 번역 영상이라 원저자 육성과 자막이 어긋나는 구간이 있을 수 있습니다. 수치는 원 발표·리포지토리를 우선하십시오.

### 2.9.3 해외 영상에서 확인한 실제 사용

**(5) AI Engineer — 원저자 발표 (254만회, 17:32)**

pstack을 만든 사람이 자기 팀 운영을 직접 설명하는 1차 자료입니다. pstack 사용법 영상이라기보다 **pstack이 왜 그렇게 생겼는지**를 보여주는 발표이고, 다른 해설 영상들이 모두 이 발표를 재료로 씁니다.
- 팀 규모: 한 달 11,000건 PR, 되돌림률 약 0.5%.
- 구조로 막은 예: Electron 앱용 자체 프레임워크 Dune에서 `useEffect`를 제품 코드에서 금지(프레임워크 API 일부만 허용), `electron-renderer`/`electron-main` 최상위 디렉터리 분리 + 의존성 분석기·린트로 상호 import 차단, 오류 메시지에 "덮지 말고 근본 원인을 고치라"는 지시 삽입. 주석은 65,824개 → 1,227개.
- 검증 예: 런타임 검증 + 기능 지도 + 재사용 가능한 전용 CLI(Chrome DevTools Protocol), 여러 기기에 걸친 알림 흐름은 TLA+, 자체 가상화 라이브러리는 Lean, UI는 속성 기반 테스트. 형식 검증은 "만능이 아니라 또 하나의 층"이라고 선을 긋습니다.

**(6) Eric Tech — 6단계로 본 스킬 조합 (50만회, 14:56)**

AI 소프트웨어 개발 생애주기 여섯 단계(기획·설계·구현·테스트·배포·유지)에 pstack 스킬을 대응시켜 설명합니다. "어떤 상황에 어떤 스킬을 묶는가"를 가장 체계적으로 보여주는 영상입니다.
- 기획: 기존 코드가 있는 브라운필드 전제라 계획 스킬이 없다는 점을 명시.
- 설계: `architect` → `arena`(여러 모델 병렬) → `interrogate`(심판이 결과 취합) 순으로 이어 붙입니다.
- 구현: `tdd` + `typescript-best-practices` + diff 청소(불필요한 주석, 무의미한 try-catch, 타입 없는 변수, 깊은 중첩 제거). 동작이 같다는 것은 테스트를 돌려 확인.
- 테스트: `create-verification-skill`(launch·diagnose·drive·evidence·cleanup), 기능별 폴더 하나, `swarm`으로 페이지별 병렬 검증, `interrogate`로 변경을 깨보기, 별도의 가혹한 품질 리뷰 레이어.
- 배포: PR 감시(babysit), 머지 충돌 해결, 리뷰 코멘트 수집, CI 수정까지 스킬이 나뉘어 있습니다.
- 유지: 대응 스킬이 없다고 명시합니다(기획으로 되돌리는 단계는 비어 있음).

**(7) Rob Shocks — 스킬 팩 비교 실측 (29만회, 12:54)**

Matt Pocock·Addy Osmani·pstack 세 팩을 같은 축에서 비교하고, "The $87 head-to-head" 챕터에서 세 팩을 같은 과제에 돌려 비용과 결과를 견줍니다.
- pstack의 성격을 한 문장으로: "증명할 수 있는가(can you prove it works)". 그래서 기획 스킬이 없고 무게가 조사·검증·사후 다중 모델 리뷰에 실려 있습니다.
- pstack을 꺼내는 조건: 재현이 안 되는 까다로운 버그, 마이그레이션, 야간 장기 실행, Cursor에서 여러 모델을 쓰는 경우.
- 반대편 결론도 분명합니다. **의례(ceremony)는 걸린 판돈에 맞춰야 한다** — 버튼 색 바꾸는 일에 PRD·태스크 분해·5축 arena 리뷰는 과합니다. 스킬을 많이 깔수록 컨텍스트만 비대해진다는 지적은 2.8절과 같은 방향입니다.

**(8) Rob Shocks — 자기 앱에 실제 적용 (21만회, 12:56)**

설치부터 실제 앱 빌드까지 화면으로 보여주는 실사용 영상입니다. 진행 순서가 그대로 재현 가능한 예시가 됩니다.
- probe(작은 스크립트로 가능성만 확인) → 기본 스캐폴딩 → `arena`로 4개 에이전트 병렬 설계 → `tdd` → 검증 → 감사(audit).
- 실무 팁: `why`는 대화 기록만 보는 게 아니라 연결된 MCP·CLI(Notion, Linear, Slack, Sentry 등)를 뒤져 결정 근거를 찾고, `recall`은 `why`를 이용해 "어디까지 했는지"를 복원합니다. `interrogate`는 여러 모델의 의견을 모으되 자동 적용하지 않습니다.
- **검증의 실익이 숫자로 나옵니다**: 감사 단계에서 에이전트가 지어낸 세부 내용 3건을 스스로 잡아냈습니다. 반면 비용은 Fable 5.1 무스킬 30분 → pstack 1시간, 토큰은 훨씬 많이 듭니다.
- 솔직한 유보: arena의 "겹치지 않는 병합" 주장은 "그렇게 설계돼 있다는 것은 보이지만, 내가 충분히 써서 확인하진 못했다"고 말합니다.

### 2.9.4 여덟 편이 공통으로 말하는 것

1. **검증 스킬을 먼저 만든다.** (1)(4)(6)(8)이 같은 순서를 말합니다. 기능 추가 전에 `create-verification-skill`로 앱을 띄우고 누르는 절차를 문서화해 두면, 이후 모든 작업이 "증거가 있는 완료"로 바뀝니다.
2. **요청은 한 줄 + 완료 조건.** (3)의 `repro first, then fix and verify`, (7)의 "done means…" 형태가 표준입니다. 단계를 길게 나열하는 것보다 완료 조건 한 문장이 라우터를 정확히 움직입니다.
3. **스킬은 골라 쓴다.** (1) ⑥, (6) 단계별 조합, (7)의 "의례는 판돈에 맞춰"가 같은 결론입니다. 라우터를 매번 거칠 필요는 없습니다.
4. **비용은 대략 2배, 토큰은 그 이상.** (1) 30분→1시간, (8) 30분→1시간이 서로 다른 사례로 같은 배수를 보여줍니다. 대신 (8)은 환각 3건 적발을 근거로 들고, (1)은 "AI의 거짓말을 잡아냈다"고 표현합니다.
5. **검증 도구 자체를 의심한다.** (4)의 eval 플레이북, (8)의 감사가 같은 취지입니다. 스킬 파일이 생겼다고 믿지 말고, 정답을 아는 간단한 동작으로 도구부터 확인해야 합니다.
6. **구조로 막고, 글로는 마지막에 쓴다.** (2)(5)의 `/correct`·`/no-comments`·린트·디렉터리 경계는 "같은 지시를 두 번 쓰지 말라"는 1.2절 원칙 5의 실물입니다.
7. **강제는 코드에, 판단은 사람에게.** (5)는 "어두운 공장이 아니다"라고 못 박고, (8)은 리뷰를 사람이 다시 한다고 말합니다. 검증은 리뷰를 없애는 게 아니라 리뷰의 대상(코드→증거)을 바꾸는 것입니다.
8. **런타임 차이를 감안한다.** 여덟 편 모두 Cursor/Claude Code 기준입니다. OpenCode·Copilot에서는 `/loop`, Custom Mode, Cloud subagent가 없거나 대체 수단이 필요합니다(3.5절).

### 2.9.5 기준에 못 미쳐 제외한 영상

억지로 채우지 않았습니다. 아래는 내용은 맞지만 조회수 기준(한국 5만 / 해외 20만)에 미달한 영상입니다.

| 제목 | 채널 (언어) | 조회수 (2026-12-10) | 제외 사유 |
|---|---|---|---|
| P-Stack Is Absolutely Incredible (Here's How I Use It) | Jan Marshal (영어) | 2.5만 | 해외 20만 미달. 실제 기능 하나를 1시간 넘게 구현하는 가장 충실한 데모라 아깝지만 기준 미달 |
| Poteto Mode + Claude Code is SOMETHING ELSE! | AICodeKing (영어) | 1.75만 (17.5K) | 해외 기준 미달. 실제 검색 버그 재현→수정→재현 데모 |
| 요즘 제일 잘나가는 개발자 로렌 탄이 공개한 스킬 직접 써봤습니다 | 달비의 작업실 (한국어) | 1.1만 | 한국 5만 미달. 기본 Claude Code와 같은 버그를 고쳐 시간 비교(36분) |
| pstack:把頂尖工程師的腦袋，裝進你的AI / pstack 深度拆解！怎麼讓 AI 全自動完成你的工作？ | P & H / Gary Chen (중문) | 8.1만 / 11만 | 해외 20만 미달. 둘 다 실제 설치·실행 데모 포함 |
| EP435 — Cursor工程師一個月 2,000 個 PR | AI懶人報 (중문) | 5.5만 | 해외 기준 미달 |
| Cursor에서 pstack으로 버그 재현, 수정, 검증까지 | 단테 (한국어) | 2.2천 | 한국 기준 미달. 검증 도구 자체의 버그를 잡은 사례라 내용은 유용 |
| Pstack 실무 프로젝트 적용방법 (todo앱 개발) | Codedeck (한국어) | 296 | 기준 미달 |
| 사람 검토 없이 한달 2500건 기능 배포? Pstack 알아보기 | (한국어) | 3만 | 한국 5만 미달 |

---

# 3부. 사용자 환경(OpenCode + GitHub Copilot)에 적용하기

## 3.1 전제

- pstack 원본은 Cursor 스킬 형식(Claude Code 도구 이름 `Read`/`Bash`/`Skill`/`Agent`, Cursor 모델 슬러그, `~/.cursor/rules/`)으로 쓰여 있습니다. OpenCode·Copilot에서 쓰려면 포팅(런타임 매핑)이 필요합니다.
- 사용자 환경은 OpenCode 2 + GitHub Copilot 구독(모델 공급) 조합으로 전제합니다. Copilot 구독으로 OpenCode에 로그인하는 경로는 GitHub이 2026-01-16 공식 지원합니다(`/connect` → GitHub Copilot → 디바이스 로그인). 출처: [GitHub Changelog](https://github.blog/changelog/2026-01-16-github-copilot-now-supports-opencode/)(1차), [OpenCode × Copilot 마켓플레이스 안내](https://github.com/marketplace/opencode-copilot).
- 확인 필요: Copilot 플랜(Pro/Pro+/Max)에 따라 접근 가능한 모델과 크레딧이 다릅니다. pstack은 기본 모델을 하드코딩하지 않고, `/setup-pstack`이 그 세션에서 실제로 열거되는 모델만 시트에 쓰도록 설계돼 있습니다.

## 3.2 포팅 지형 (2026-12-09 기준, 실측)

| 리포지토리 | 성격 | 규모 | OpenCode | Copilot | 한 줄 판단 |
|---|---|---|---|---|---|
| [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) | 공식 원본(Lauren Tan) | — | ✗ (Cursor/Claude Code) | ✗ | 기준점. 모든 포팅의 upstream |
| [`michael-denyer/pstack-claude`](https://github.com/michael-denyer/pstack-claude) | 다중 런타임 포팅 + npx/brew 설치기. Cursor 전용 프리미티브를 각 런타임으로 번역해 설치 | ★5,373, fork 522, MIT, 최근 푸시 2026-12-08 | ✓ OpenCode 2 네이티브 플러그인 | ✓ CLI + 앱 | 권장. 문서가 가장 정확하고, 테스트 범위를 스스로 밝힘 |
| [`backnotprop/pstack`](https://github.com/backnotprop/pstack) | upstream 미러 + 하네스 중립 문구 수정. `skills` CLI로 설치 | ★6,427, fork 468, MIT | △ 스킬만(라우팅 없음) | ✗ (claude/codex/pi/antigravity/opencode) | 가장 가벼움. 라우팅·서브에이전트 자동 등록 포기 |
| [`kyeshmz/opencode-pstack`](https://github.com/kyeshmz/opencode-pstack) | upstream 6시간 주기 미러 + OpenCode 설치 스크립트(변환 규칙마다 hit-count 검증) | ★1, MIT, `.upstream-sha` a3f1496 | ✓ 스킬·에이전트·슬래시 커맨드 래퍼(자동 라우팅 훅은 없음) | ✗ | OpenCode 전용을 원하고 설치 스크립트를 감사할 수 있을 때. README가 낡음(23개 표기) |

> `poteto` 본인 계정에는 `pstack` 리포지토리가 없습니다(확인: `poteto/pstack` 404). 공식 배포처는 `cursor/plugins`입니다.

## 3.3 OpenCode 2에 설치하기

### 방법 A (권장): pstack-claude의 네이티브 플러그인

요구 사항: OpenCode 2 이상. OpenCode 1은 미지원입니다(`README`: "OpenCode 1 is unsupported").

**설치 — Git 패키지로 (권장)**
```bash
opencode plugin add 'github:michael-denyer/pstack-claude#main'
opencode plugin check 'github:michael-denyer/pstack-claude#main'
opencode plugin update 'github:michael-denyer/pstack-claude#main'
```

- 커밋 고정(pinned) 참조는 자동 전진하지 않습니다.
- 설치 직후 `check`가 "패키지 플러그인 없음"을 보고하면 서버 로딩을 기다렸다가 다시 확인합니다.

**설치 — 로컬 체크아웃 경로로**

1. 리포지토리를 클론합니다.
2. `~/.config/opencode/opencode.jsonc`의 기존 `plugins` 배열에 `plugins/pstack/opencode`의 절대 경로를 추가합니다.
    - Windows 예: `C:/Users/<name>/pstack-claude/plugins/pstack/opencode`
3. OpenCode를 재시작합니다(체크아웃 갱신 후에도 재시작).

**설치기가 하는 일 / 확인할 것**

- 스킬을 `pstack-` 접두사 ID로 등록합니다(예: `pstack-poteto-mode`). 플러그인은 `pstack:poteto-agent`, `pstack:comment-sicko` 등 4개 에이전트를 OpenCode 서브에이전트로 등록합니다.
- 라우팅은 루트 세션의 매 모델 스텝에서 주입됩니다(컴팩션 이후 포함).
- 라우팅이 안 보이면 `opencode api get /api/skill`로 각 `pstack-` 경로가 이 플러그인 소속인지 확인합니다. 같은 ID의 충돌 스킬은 먼저 정리합니다.
- 라우팅 끄기: 모델 시트의 `session hook: off`.
- 이전에 `~/.agents/skills`에 pstack 스킬을 링크했다면, 이 체크아웃을 가리키는 링크만 골라 제거한 뒤 플러그인을 씁니다(중복 로드 방지).
- 제거: 설정의 경로를 빼고 재시작, 또는 `opencode plugin remove`(정확한 Git 스펙).

**모델 설정(시트)**

- 경로: `${XDG_CONFIG_HOME:-~/.config}/opencode/pstack-models.md`
- 로드: `opencode.jsonc`의 `instructions` 배열에 이 경로를 추가합니다. (훅 설정은 플러그인이 직접 읽음)
- OpenCode의 `subagent` 도구에는 effort 필드가 없습니다. 그래서 `/setup-pstack`은 effort 질문을 건너뛰고, 시트에 `default effort` 줄과 `@level` 접미사를 쓰지 않습니다. 변형(variant)이 필요하면 모델 ID에 `providerID/modelID#variant`.
- 모델 ID는 `models` 도구(세션 내)로 조회해서 확인된 것만 기입합니다. `inherit-parent`/`auto`는 `model` 생략입니다.

### 방법 B: 스킬만 (라우팅 없음)

**B-1. backnotprop 미러**
```bash
npx skills add backnotprop/pstack
```
스킬 목록에서 고르고, 대상 에이전트로 OpenCode를 선택합니다. 장점은 순수 Agent Skills 폴더라 어디든 붙는다는 점입니다. 단점은 자동 라우팅이 없다는 것입니다. 매 작업마다 `poteto-mode`를 이름으로 불러야 하고, 서브에이전트 타입·모델 매핑은 직접 처리해야 합니다. `poteto-mode` 없이 개별 스킬만 쓰는 용도로는 충분합니다.

**B-2. kyeshmz OpenCode 전용 설치기** (자동 라우팅은 없지만 `/poteto-mode`를 슬래시 커맨드로 쓸 수 있게 래퍼를 생성)
```bash
curl -fsSL https://raw.githubusercontent.com/kyeshmz/opencode-pstack/main/bootstrap.sh | bash
```

- 요구: Git, Python 3, Bash. 실행한 머신의 경로로 설치됩니다. 재실행 = 업데이트. 교체 파일은 `opencode-pstack-backups/`에 백업됩니다.
- 설치 위치(전역 베이스 `${XDG_CONFIG_HOME:-$HOME/.config}/opencode`): 스킬 `skills/<id>/SKILL.md`, 서브에이전트 `agents/<id>.md`, 슬래시 커맨드 래퍼 `commands/<id>.md`, 모델 선택 `instructions/pstack-models.md`, 경로 지침 `AGENTS.md`.
- 중요한 차이: 이 설치기는 "OpenCode V2는 설정의 `instructions` 배열을 로드하지 않는다"는 전제로, `opencode.json(c)`를 수정하지 않고 전역 `AGENTS.md`에 표시 블록을 추가합니다. 방법 A와 모델 시트 로딩 방식이 다르므로, 둘을 섞으면 모델 선택이 안 먹는 것처럼 보일 수 있습니다.
- `disable-model-invocation: true`는 이 경로에서도 유지됩니다(수동 호출 전용).
- 기본 모델 시트는 모든 역할이 `inherit-parent`(부모 모델 상속)로 시작합니다(시트 첫 줄에 `budget: inherit parent`). 즉 갓 설치하면 멀티 모델 교차 검증이 꺼진 상태이고, `/setup-pstack`으로 직접 골라야 켜집니다.
- 한계(문서 명시): OpenCode에는 Cursor Custom Mode, `/loop`, 클라우드 에이전트 VM, `cursor-team-kit`이 없습니다. 백그라운드는 로컬이며 노트북을 닫아도 계속된다고 가정하면 안 됩니다. `automations/benny`는 등록되지 않습니다.

### OpenCode의 알려진 실무 함정 (외부 확인)

- Copilot 공급자에서 모델이 0개로 보이는 알려진 이슈가 있습니다(`model_picker_enabled: false` 필터). OpenCode 2에서는 `auto` 모델이 대안으로 제시되었습니다. 증상이 나오면 모델 목록이 비었는지부터 확인합니다. 출처: [opencode issue #42083](https://github.com/anomalyco/opencode/issues/42083)(2차/이슈 트래커).
- OpenCode의 서브에이전트는 `skill` 도구를 거부하도록 되어 있어, 브리프에 `poteto-mode/SKILL.md`의 절대 경로를 넣어 읽게 합니다(포팅 문서가 명시).

## 3.4 GitHub Copilot CLI / Copilot 앱에 설치하기

```bash
copilot plugin marketplace add michael-denyer/pstack-claude
copilot plugin install pstack@pstack-claude
```

- CLI와 GitHub Copilot 앱이 `~/.copilot`을 공유합니다. 설치 후 새 세션을 시작합니다.
- 로컬 체크아웃을 시험하려면 그 절대 경로를 `copilot plugin marketplace add`에 넘깁니다.
- 모델 기본값이 없습니다. Copilot은 플랜·정책에 따라 접근 모델이 달라서 pstack이 기본 모델을 넣지 않습니다. 역할 모델이 필요한 첫 스킬이 자동으로 `setup-pstack`을 실행하고, `ask_user`로 티어·패널 슬롯마다 한 질문씩(모델 목록은 `task` 도구의 `model` enum에서, 벤더별 그룹, 추천 모델 없음) 물은 뒤 `${COPILOT_HOME:-~/.copilot}/pstack-models.md`에 씁니다.
- 모델 시트는 워크스페이스 밖이라 직접 읽으면 경로 권한을 묻습니다. SessionStart 훅이 시트를 검사해 역할 줄을 세션 컨텍스트에 주입하므로, 시트를 직접 `view`하지 말라는 것이 문서 지침입니다.
- 스킬 호출: 에이전트는 bare name으로 로드(`skill` 도구에 `poteto-mode`), 사용자는 CLI 프롬프트에 `/pstack:<skill>`. CLI 1.0.89에서는 bare `/<skill>`이 "unknown command"로 실패합니다.
- 에이전트는 접두사를 유지합니다: `pstack:poteto-agent`, `pstack:comment-sicko`. VS Code 에이전트 창은 이 타입을 거부하므로 `general-purpose`로 보내고 프롬프트에서 지침 파일을 읽게 해야 합니다.

**검증 범위(공식 문서 그대로)**

- 설치·라우팅·에이전트 디스패치·최초 설정은 CLI에서 스모크 테스트되었습니다. 테스트된 CLI 버전은 1.0.87 ~ 1.0.92입니다.
- Copilot 앱은 2026-09-25 수동 점검에서 라우팅·최초 설정·에이전트 디스패치·`session hook: off`·앱 전용 도구가 통과했습니다.
- `tests/copilot-smoke.sh`는 임시 `COPILOT_HOME`에 설치해 위 항목들을 `events.jsonl`로 확인하며, 프리미엄 요청 약 20개를 소모하고 CI에서는 돌지 않습니다.

**알려진 결함·제약 (전부 공식 문서 기재)**

1. `copilot -p` 이슈(1.0.92): CLI가 캐시한 실험 배정에서 computer use가 켜지면 `-p`(비대화형) 세션은 플러그인 스킬을 하나도 로드하지 않고 `skill` 호출이 "Skill not found"를 반환합니다. 대화형 세션·훅·에이전트는 영향이 없습니다.
2. 세션 시작 컨텍스트 병합(1.0.87~1.0.92): 여러 플러그인의 SessionStart 컨텍스트가 합쳐집니다(과거엔 마지막 것만 남았다는 이슈 [copilot-cli#3589](https://github.com/github/copilot-cli/issues/3589)). 향후 버전이 병합을 없애면 `~/.copilot/copilot-instructions.md`에 상시 지침을 넣는 대안을 씁니다(`setup-pstack`이 제안).
3. Windows PowerShell 훅: 각 훅의 `powershell` 문자열이 `command` 대신 실행됩니다.
    - SessionStart는 PowerShell 어댑터가 시트를 검사해 라우팅 지침을 넣습니다(정상 동작).
    - PreToolUse는 아무 결정 없이 exit 0 → ① 플러그인 내부 파일 읽기에 경로 접근 권한 요청이 뜸 ② 등록 스크립트도 일반 권한 흐름 ③ `task` 모델 검증(시트에 없는 모델 거부)이 작동하지 않음.
    - 어댑터는 `-ExecutionPolicy Bypass`로 실행되지만, 그룹 정책이 실행 정책을 강제하는 머신에서는 훅이 실패하고 지침이 로드되지 않습니다. 되돌릴 수 없는 정책 변경이므로 사용자 판단이 필요합니다.
4. 플러그인 파일 접근: Copilot은 워크스페이스와 임시폴더로 파일 접근을 제한합니다. POSIX에서는 PreToolUse 훅이 플러그인 내부 `view`와 등록 스크립트 실행을 승인하지만, 훅이 없는 설치(스킬만 설치, 훅 비활성)에서는 `--add-dir <플러그인 경로>` 또는 세션 내 `/add-dir`이 필요합니다. GitHub 마켓 설치 경로는 `${COPILOT_HOME:-~/.copilot}/installed-plugins/<marketplace>/pstack`.
5. 스킬 목록 잘림: Copilot은 큰 플러그인의 스킬을 프롬프트에 일부만 나열합니다(문자 예산으로 알파벳 꼬리 잘림). 목록에 없어도 이름으로 로드됩니다.
6. 모델 enum 제약: `setup-pstack`은 `task` 도구의 `model` enum에 실제로 보인 ID만 씁니다. 시트가 유효한 동안 PreToolUse 훅은 `pstack:*` 에이전트에 대해 시트에 없는 모델을 거부하고 저장된 ID를 이유에 나열합니다. 다른 모델로 재시도하지 마십시오.
7. 부모 모델 하한: 패널을 지휘하는 부모 세션은 최소 `gpt-5.4-mini` 또는 Sonnet급 이상을 권장합니다. "Haiku급에서는 스모크 실행의 절반에서 사용자가 고르지 않은 모델이 선택되었다."

## 3.5 런타임별 차이 — 무엇이 되고 무엇이 안 되나

| pstack이 쓰는 것 | OpenCode 2 | GitHub Copilot (CLI/앱) |
|---|---|---|
| 스킬 호출 | `skill` 도구, ID는 `pstack-<name>` | `skill` 도구, bare name (`poteto-mode`) |
| 서브에이전트 | `subagent`(`agent`, `description`, `prompt`), `pstack:poteto-agent` 그대로 | `task`(`agent_type`, `model`, `mode`, `name`, `prompt`). VS Code는 `general-purpose` 우회 |
| 병렬 N개 | N개 `subagent` 호출 | 한 응답에 N개 `task` 호출 |
| 백그라운드 | `subagent`의 `background: true` + `sessionID` | `mode: "background"` + `read_agent`/`write_agent`/`list_agents` |
| 되돌릴 수 있는/없는 작업 구분 | 동일 | 동일 |
| 할 일 목록 | `todowrite`(전체 목록) | 세션 DB의 `todos` 테이블(`sql` 도구) |
| 사람에게 선택지 질문 | `question` 도구 | `ask_user`(단일 선택만, UI가 자유 입력 추가) |
| 모델 지정 | `providerID/modelID` 또는 `#variant`. effort 필드 없음 | `task`의 `model` + `reasoning_effort`(시트의 `@level` 또는 `default effort`) |
| 다중 벤더 교차 검증 | "사용자가 그 모델들을 명시적으로 요청했을 때만 다른 프로바이더 사용. 아니면 상속하고 모델 다양성이 확립되지 않았음을 보고" | "패널은 `task`의 model 목록에서 벤더가 다른 모델로 채울 것. 한 벤더만 닿으면 effort를 달리하고 판정에 다양성 축소를 명시" |
| 루프/자동 재기동 | `schedule_create` 없음(2.4.4). 실험적 `automation_create`는 로컬 세션에서 서버가 살아 있는 동안만 자가 기동 가능 | CLI: `loop` 스킬 없음 → 매 턴 직접 재실행 또는 사용자 재호출. 앱: `save_session_automation` |
| 격리 작업(워커) | 별도 워크트리 직접 생성 (`isolation: "worktree"` 동등물 없음) | CLI: `git worktree add` 후 `task`. 앱: `create_session`이 워커별 워크트리 세션 |
| PR 감시(`watch-pr`) | 가능(bun + gh/origin) | 가능(등록 스크립트로 실행) |
| 스택 PR | 직접 | CLI: `gh`/`origin` 레이어당 워크트리. 앱: `pr-stack` 스킬 |
| 트랜스크립트 기반 스킬(`reflect`, `recall`, `show-me-your-work`) | `opencode session list/export`로 우회(파이프 대신 파일 리다이렉트) | `${COPILOT_HOME}/session-state/<id>/events.jsonl` |
| 검증 스킬 생성 위치 | `<repo>/.opencode/skills/` | `<repo>/.github/skills/` |
| 지침 파일 | `AGENTS.md` | `AGENTS.md`, `.github/copilot-instructions.md`, `~/.copilot/copilot-instructions.md` |

정리하면, OpenCode는 모델·effort를 섬세하게 지정하는 능력이 약하고(변형 ID로만), Copilot은 모델·effort·앱 도구가 가장 풍부하지만 Windows 훅과 `-p` 결함이 있습니다. 두 환경 모두 Cursor의 `/loop`·Custom Mode·클라우드 에이전트는 없습니다.

## 3.6 실질적 효과 분석

### (1) 검증 루프 — 가장 확실한 효과

- pstack의 효과는 대부분 에이전트가 자기 결과를 볼 수 있게 만드는 데서 나옵니다. 원저자: "검증 없이는 에이전트가 자기 작업의 결과를 볼 방법이 없으니 반복(loop)할 수가 없다." `[1차 인터뷰]`
- 따라서 `/create-verification-skill` 하나만 도입해도 OpenCode/Copilot에서 효과가 납니다. 이 스킬은 런타임 중립적입니다(브라우저/CDP, PTY, HTTP 등 프로젝트에 맞는 하네스를 스스로 고름). Copilot에서는 출력 위치만 `.github/skills/`로 달라집니다.
- 기대 효과(근거 수준): "빌드 성공했습니다"에서 멈추던 에이전트가 실제 화면·값·스크린샷을 붙여 보고하게 되어, 사람이 매번 수동 확인하던 병목이 줄어듭니다. `[1차 문서 + 영상]`
- 기대 효과(미검증): slop 코드 감소율, PR당 결함률 같은 정량 효과는 공개된 측정치가 없습니다. 원저자조차 "이 방법이 성능을 얼마나 올렸다"는 수치를 제시하지 않고, 3자 해설도 "방법론이지 벤치마크 주장이 아니다"라고 못박습니다. `[2차]` 사내 도입 시에는 자체 A/B(같은 작업 2회, pstack 유/무)로 확인하는 편이 정직합니다. Eval 플레이북이 정확히 그 도구입니다(블라인드 3-arm).

### (2) Copilot의 멀티 벤더 접근성 × arena/interrogate — 조건부 성립

- `arena`(같은 브리프 N개 시도 + 다른 벤더 심판)와 `interrogate`(다른 모델이 실제로 돌려 깨보기)는 벤더가 다른 모델이 있어야 의미가 있습니다.
- Copilot 구독은 한 계정에서 여러 벤더 모델을 노출합니다. 공식 가격표에 OpenAI(GPT-5.3-Codex, GPT-6 계열 등), Anthropic(Opus 4.8/5.5, Sonnet 4.6, Haiku 4.5), Gemini 4 / Gemini 3.8, Grok 4.5 / 4.6 / 4.7이 함께 실려 있습니다(2026-12-09 확인). 따라서 이론적으로는 교차 검증이 가능합니다. Copilot 매핑 문서도 "패널은 Claude/GPT/Gemini/Grok 등 벤더가 다른 모델로 채우라"고 안내합니다.
- 그러나 OpenCode 경로에서는 자동으로 그렇게 하지 않습니다. OpenCode 매핑은 "사용자가 그 모델들을 명시하지 않으면 상속하고, 다양성이 확립되지 않았다고 보고"합니다. OpenCode + Copilot 사용자가 진짜 교차 검증을 얻으려면 `/setup-pstack`에서 패널에 서로 다른 프로바이더 모델을 직접 지정해야 합니다(예: `arena runners: github-copilot/claude-opus-…, github-copilot/gpt-…`).
- Copilot CLI/앱 경로는 이 부분이 더 낫습니다. `task` 도구의 model enum에서 벤더별로 고르게 하고, 한 벤더만 닿으면 effort로 다양화하고 판정에 축소를 명시하도록 강제합니다.
- 결론: "Copilot 요금제 하나로 여러 회사 모델에게 서로의 코드를 검토하게 한다"는 목표는 CLI/앱 경로에서 가장 잘 성립하고, OpenCode 경로에서는 수동 설정이 필요합니다.

### (3) 토큰·시간 비용

- pstack은 구조적으로 더 비쌉니다. 서브에이전트 다수 + 검증 패스 + 패널(항목당 1 에이전트) + 재시도가 붙기 때문입니다.
- Copilot은 2026-06-01부터 사용량 기반(AI 크레딧, 1크레딧=$0.01)입니다. 모델별 토큰 단가가 공개돼 있습니다(1M 토큰당): Claude Opus 5.5 입력 $4 / 출력 $20, GPT-5.3-Codex $1.75 / $14, Claude Opus 4.8 $5 / $25 등. 플랜 포함 크레딧: Pro $15/월, Pro+ $70/월, Max $100/월(플랜 페이지 기준). 출처: [GitHub Docs — Models and pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing), [Copilot 플랜](https://github.com/features/copilot/plans)(1차).

거친 추정 `[추정, 토큰 가정에 따라 2~5배 변동]` — Opus 5.5 단가 기준:

| 실행 유형 | 구성(가정) | 대략 비용 |
|---|---|---|
| 가벼운 단발 스킬(`/how`, `/why`) | 서브에이전트 1 × (40k in / 8k out) | 약 $0.32 |
| `bug fix` 플레이북 1회 | 메인(120k/15k) + 서브에이전트 4 × (40k/8k) | 약 $2.1 |
| `arena` 3후보 + 심판 | 4 × (40k/8k) + 코디네이터 | 약 $2.0 ~ $2.6 |
| `interrogate` 4인 패널 | 4 × (40k/4k) | 약 $1.7 |
| `autopilot-full` 큐 3건 | 위 bug fix급 × 3 + 검증 swarm | 약 $8 ~ $12 |

→ Pro 플랜($15/월 크레딧)이면 `poteto-mode` 풀코스 6~7회, 또는 autopilot 1~2밤이면 소진될 수 있습니다. Pro+($70)면 30회 남짓입니다. 싼 모델을 코드 역할에 배치하면 크게 줄어듭니다(예: GPT-5.3-Codex $1.75/$14 → 약 1/3). `/setup-pstack`의 reasoning budget(`small`/`medium`/`large`) 선택만으로도 역할별 토큰이 줄어듭니다.

시간 비용: 검증·재현 패스가 늘어나므로 작업 시간은 1.3~2배가 흔합니다. 영상의 "30분 → 1시간" 사례와 방향이 일치하지만 그 수치는 개별 사례입니다. `[영상]`

### (4) 사용자가 얻지 못하는 것

- `/loop` 기반 장시간 자율 루프(OpenCode: 자동 기동 수단 제한적 / Copilot CLI: 없음).
- Cursor Custom Mode(세션 내내 라우터 유지). 대신 Copilot은 SessionStart 훅이 매 세션 지침을 넣고, OpenCode는 매 모델 스텝 주입이라 유사 효과가 있습니다.
- `/deslop`, `control-ui`, `control-cli`(cursor-team-kit), `bugbot`, Cursor Projects/Automations.
- 어느 경로에서도 실제 모델 준수(compliance)는 미검증입니다(포팅 문서가 반복해서 밝히는 한계). 즉 "플레이북대로 행동하는가"는 본인이 관찰해야 합니다.

## 3.7 현실적 도입 전략 (권장 순서)

실패해도 손실이 작은 순서로 진행합니다.

**0단계 — 하루, 비용 0에 가깝게: 개념만**

- 3.5절 표만 읽고, 지금 쓰는 도구에서 무엇이 안 되는지 먼저 인정합니다. 안 되는 걸 억지로 붙이면 유지비만 늘어납니다.

**1단계 — 반나절: OpenCode에 스킬만 얹기 (B-1)**
```bash
npx skills add backnotprop/pstack   # poteto-mode, how, why, architect, tdd, unslop, no-comments 정도만 선택
```

- 목적은 프롬프트 습관을 먼저 바꾸는 것입니다. "완료 조건 + 증거 요구"를 매번 쓰는 연습을 합니다. 라우팅이 없어도 `poteto-mode`를 이름으로 부르면 플레이북은 동작합니다.
- 판단 기준: 1주일 써 보고 ① 답변에 증거가 붙는가 ② 손으로 확인하던 일이 줄었는가. 아니면 여기서 멈춰도 손실이 없습니다.

**2단계 — 핵심 투자: 검증 스킬 하나**

- 지금 가장 자주 건드리는 리포지토리에서 `/create-verification-skill`을 실행합니다(OpenCode: `pstack-create-verification-skill`, 또는 방법 A 설치 후 `skill` 도구).
- 산출물 `.opencode/skills/verify-<app>/`을 커밋합니다. pstack 도입 효과의 실질적 대부분이 이 단계에서 나옵니다.
- 이 단계만으로도 "빌드 성공" 보고가 "실제 화면 증거" 보고로 바뀝니다.

**3단계 — Copilot CLI/앱에 정식 플러그인 (방법 A)**
```bash
copilot plugin marketplace add michael-denyer/pstack-claude
copilot plugin install pstack@pstack-claude
# 새 세션 → 첫 역할 모델 요청 시 setup-pstack이 자동 실행
```

- `/setup-pstack`에서 reasoning budget은 `small` 또는 `medium`부터 시작합니다. 코드 역할엔 싼 모델, 판단·패널에만 강한 모델을 둡니다.
- 패널은 처음엔 2개(다른 벤더 2곳)로 시작합니다. 4개는 비용이 2배입니다.
- Windows라면 3.4절 결함 3(PreToolUse)을 미리 알고 시작합니다. 경로 권한 프롬프트가 잦으면 `--add-dir`/`/add-dir`로 플러그인 경로를 추가합니다.

**4단계 — 습관이 붙은 뒤에만 자율 실행**

- `autopilot-stack`(머지 제외)부터 시작합니다. `show-me-your-work`를 켜고, 아침에 `decisions.tsv`의 Attention 섹션만 읽습니다.
- `autopilot-full`(자동 머지)은 ① 검증 스킬이 안정적으로 통과하고 ② 그 저장소에서 실패 패턴을 2~3번 `/correct`로 구조에 박아 넣은 뒤에 씁니다.

**5단계 — 자기 것으로**

- `/automate-me`로 자기 이름의 `-mode` 스킬을 만듭니다(내 대화 기록에서 내 습관을 뽑음). 영상의 결론과 같습니다. "목표는 포테토 모드가 아니라 내 모드."
- 반복되는 실수는 `/correct`로 가장 강한 층(아키텍처 → 타입/린트/CI → 테스트 → 문서)에서 막습니다.

**하지 말 것**

- `arena`/`interrogate`를 습관처럼 돌리기(설계가 비싸게 되돌릴 때만).
- 1줄 수정에 `/poteto-mode`.
- 포팅 문서를 읽지 않고 "플러그인 설치했는데 라우팅이 안 된다"고 판단하기(대개 `session hook`, `AGENTS.md` 블록, `--add-dir` 중 하나).

## 3.8 트러블슈팅 체크리스트

| 증상 | 먼저 볼 것 |
|---|---|
| OpenCode에서 스킬이 안 보임 | OpenCode 2인지 확인(1 미지원). `opencode api get /api/skill`, `pstack-` 경로 소속 확인. `~/.agents/skills`의 중복 링크 제거 |
| OpenCode에서 모델 선택이 안 먹음 | 시트 경로 `${XDG_CONFIG_HOME:-~/.config}/opencode/pstack-models.md`. 방법 A는 `instructions` 배열, 방법 B(kyeshmz)는 전역 `AGENTS.md` 블록 — 섞지 말 것 |
| OpenCode에서 Copilot 모델이 0개 | 공급자 모델 목록 확인([이슈 #42083](https://github.com/anomalyco/opencode/issues/42083)), OpenCode 2의 `auto` 모델, 재인증 |
| Copilot에서 `/poteto-mode`가 unknown command | 사용자는 `/pstack:poteto-mode`. 에이전트는 `skill` 도구에 bare name |
| Copilot에서 스킬 목록에 일부가 없음 | 정상(문자 예산). 이름으로 로드됨 |
| Copilot `-p`에서 "Skill not found" | 1.0.92 computer-use 캐시 이슈. 대화형으로 실행하거나 캐시 클리어 |
| Copilot Windows에서 경로 권한 프롬프트 폭주 | PreToolUse가 Windows에서 무결정 → `--add-dir`/`/add-dir` |
| Copilot에서 `task`가 모델을 거부 | 시트에 없는 모델. 이유에 나열된 저장 ID로 재시도. 다른 모델로 우회 금지 |
| 라우팅이 매 세션 안 붙음 | 시트 `session hook: on`, 또는 `~/.copilot/copilot-instructions.md` 상시 지침 |
| 검증 스킬이 "통과"만 하고 엉뚱한 버튼을 누름 | 스킬을 직접 읽고 `features/` 지도가 실제 UI와 맞는지 확인. `/maintain-verification-skill` |

---

# 4. 참고자료

## 4-1. 1차 출처 — 공식 리포지토리·문서

| 자료 | 성격 | URL |
|---|---|---|
| pstack 공식 리포지토리(v0.15.51, 커밋 ecaecf2, MIT, Lauren Tan) | 1차, 원본 | https://github.com/cursor/plugins/tree/main/pstack |
| pstack README(선언문·설치·22 플레이북·스킬 표·24 원칙) | 1차 | https://github.com/cursor/plugins/blob/main/pstack/README.md |
| 공식 가이드 10장(설치→라우팅→이해→설계→구현→검증→야간→원칙→커스터마이즈→함정) | 1차 | https://github.com/cursor/plugins/tree/main/pstack/docs/guide |
| 라우터 원문 `skills/poteto-mode/SKILL.md`(Non-negotiables, Autonomy, Subagents, 답변 규칙) | 1차 | https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md |
| `bug-fix` 플레이북(6단계) | 1차 | https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md |
| `setup-pstack` 스킬(역할 시트, effort, 검증 제안) | 1차 | https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md |
| 서브에이전트 정의 `poteto-agent`, `comment-sicko` | 1차 | https://github.com/cursor/plugins/tree/main/pstack/agents |
| Claude Code 어댑터 문서 | 1차 | https://github.com/cursor/plugins/blob/main/pstack/docs/harness/claude-code.md |
| pstack 플러그인 추가 PR #73 | 1차 | https://github.com/cursor/plugins/pull/73 |
| Lauren Tan, pstack 공개 글(2026-05-27, "1만 번 사용") | 1차, 원저자 | https://www.linkedin.com/posts/laurenelizabethtan_cursor-pstack-the-skills-behind-10000-activity-7465439429042737152-ADbv |
| Cursor 공식 블로그 — SpaceX 인수 완료(2026-08-14) | 1차 | https://cursor.com/blog/joining-spacex |
| SpaceX 8-K(합병 완료, 2026-08-14) | 1차(SEC 공시) | https://www.sec.gov/Archives/edgar/data/1181412/000162828026056945/spcx-20260814.htm |

## 4-2. 1차 출처 — 포팅 프로젝트 공식 문서

| 자료 | 성격 | URL |
|---|---|---|
| `michael-denyer/pstack-claude` README(20여 런타임 설치, Copilot/OpenCode 절) | 1차(포팅 공식) | https://github.com/michael-denyer/pstack-claude |
| `docs/reference.md`(런타임 지원·검증 수준·OpenCode 2.3.2 상태·Copilot 훅 상세) | 1차 | https://github.com/michael-denyer/pstack-claude/blob/main/docs/reference.md |
| `CHANGES.md`(OpenCode 플러그인 도입 경위, 2.2.5/2.0.30 테스트 기록) | 1차 | https://github.com/michael-denyer/pstack-claude/blob/main/CHANGES.md |
| Copilot 매핑(`copilot-tools.md`: bare name, `ask_user`, 모델 enum, 벤더 다양성, 앱 vs CLI) | 1차 | https://github.com/michael-denyer/pstack-claude/blob/main/plugins/pstack/skills/poteto-mode/references/copilot-tools.md |
| OpenCode 매핑(`opencode-tools.md`: `pstack-` ID, effort 없음, `automation_create`) | 1차 | https://github.com/michael-denyer/pstack-claude/blob/main/plugins/pstack/skills/poteto-mode/references/opencode-tools.md |
| 런타임별 모델 시트 경로(`setup-pstack/references/runtimes.md`) | 1차 | https://github.com/michael-denyer/pstack-claude/blob/main/plugins/pstack/skills/setup-pstack/references/runtimes.md |
| `kyeshmz/opencode-pstack` INSTALL.md(설치 경로, instructions 미로드 전제, 한계) | 1차(포팅) | https://github.com/kyeshmz/opencode-pstack/blob/main/INSTALL.md |
| `backnotprop/pstack` README·MIRROR.md(미러 정책, 스킬 의존 관계) | 1차(미러) | https://github.com/backnotprop/pstack |

## 4-3. 영상 출처 (제목·채널·조회수·게시일 확인: 2026-12-10)

채택 기준은 요청대로 **한국 영상 5만 회 이상, 해외 영상 20만 회 이상**입니다. 조회수는 유튜브 영상 페이지·검색 결과의 표시값(반올림)이며, 정확한 값이 확인된 곳은 병기했습니다. 조회수는 계속 변합니다. 영상에서 확인한 실제 사용 예시는 2.9절에 정리했습니다.

| 제목 | 채널 (언어) | 게시일 | 조회수 (2026-12-10) | 유형 | URL |
|---|---|---|---|---|---|
| 요즘 자꾸 뜨는 pstack 어설프게 말고 제대로 파헤쳐 보기 | 김플립 - LLM 코딩 (한국어) | 2026-10-23 | 216,828회 (21.7만) | 실습 해설 | https://www.youtube.com/watch?v=u2oDdU6z4Bw |
| AI 코드 슬롭 안 만드는 법 — SpaceX Grok Bot 팀이 PR 1만 개를 내보내고 0.5%만 되돌린 장치들 | AgentOS (한국어) | 2026-11-15 | 303,534회 (30.4만) | 발표 해설 | https://www.youtube.com/watch?v=ueA116hO_ho |
| 실제 Cursor 개발에 쓰이는 고품질 코딩 스킬, /Pstack 사용법 | AI학과 민둥이 \| 요즘 AI 사용법 (한국어) | 2026-10-16 | 6.5만회 (64,996회, 12-07) | 사용법 요약 | https://www.youtube.com/watch?v=gAt_rRweR7Q |
| [한영자막] Cursor 핵심 개발자 Lauren Tan: AI 에이전트를 실전에서 제대로 신뢰하는 법 (xAI GrokBot 워크숍) | Tech Bridge (한국어 자막) | 2026-09-12 | 168,003회 (16.8만) | 워크숍 번역 | https://www.youtube.com/watch?v=jLKQp4SgGr0 |
| All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | AI Engineer (영어) | 2026-11-14 | 254만회 | 원저자 발표(1차) | https://www.youtube.com/watch?v=O_zcc6Xl12g |
| Pstack: How a Cursor Engineer Ships Code With AI | Eric Tech (영어) | 2026-10-15 | 50만회 (API 집계 447.8K~452.8K) | 6단계 설명 | https://www.youtube.com/watch?v=4wBVuj2an8E |
| Pocock vs Pstack vs Osmani: Which Skill Pack Wins? | Rob Shocks - Switch Dimension (영어) | 2026-10-07 | 29만회 | 비교 실측 | https://www.youtube.com/watch?v=sU9MW8Ycq2M |
| Pstack Is Agent Overkill. Use It Anyway! | Rob Shocks - Switch Dimension (영어) | 2026-09-08 | 21만회 | 실사용 후기 | https://www.youtube.com/watch?v=lUhXa8GiXns |

김플립 영상에서 인용한 주장 중 1차 출처로 교차 확인한 것: gstack 대비 구조, 0→1 도구가 아님, prototype 단계의 원칙 역전, create-verification-skill의 중요성, 야간 실행+show-me-your-work+ketchup, `disable-model-invocation`, 단계 누락 방지 장치, 모델이 좋아질수록 덜어낸다는 점, 커서→스페이스X 인수. 수치(플레이북 23, 스킬 32, 단어 수)는 원문과 달라 본문에서 실측치를 사용했습니다.

기준에 미달해 뺀 영상(Jan Marshal 2.5만, AICodeKing 1.75만, 달비의 작업실 1.1만, P & H 8.1만, Gary Chen 11만, AI懶人報 5.5만 등)은 2.9.5절에 사유와 함께 따로 적었습니다.

## 4-4. 2차 자료 (맥락 보강용, 사실 근거로는 사용하지 않음)

| 자료 | 성격 | URL |
|---|---|---|
| Matt Pocock × poteto 인터뷰(2026-09-30, 31.4만 회) — 신뢰 사다리, 검증 우선, 2,500 PR 자기 보고 | 1차 인터뷰(영상) | https://developerstv.com/video/oaby01jrh3n7s7p |
| 같은 인터뷰 전문(타임스탬프 포함) | 전사 | https://youtube2text.diguardia.org/v/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a-month-at-spacex-MN9dGgmLyso |
| modernEngineer, "Inside pstack"(커밋 9580c23, v0.15.32 기준 해설) | 2차 해설 | https://modernengineer.dev/en/library/pstack-teardown |
| The Neuron, "pstack explained"(2026-09-10) | 2차 해설 | https://www.theneuron.ai/explainer-articles/pstack-explained-lauren-tans-system-for-trustworthy-ai-agents/ |
| Flavio Copes, "A deep dive into pstack"(2026-08-21) | 2차 해설 | https://flaviocopes.com/pstack/ |
| bsbarkur, "Lauren Tan's agent kitchen"(2,500 PR 수치의 한계 지적) | 2차 해설 | https://bsbarkur.github.io/explainers/poteto-pstack/ |
| Barnaby Robson, "On pstack"(2026-10-05) | 2차 해설 | https://barnabyrobson.org/on-pstack/ |
| GitHub Changelog — Copilot이 OpenCode 인증 공식 지원(2026-01-16) | 1차(공식 공지) | https://github.blog/changelog/2026-01-16-github-copilot-now-supports-opencode/ |
| GitHub Docs — Copilot 모델·가격(토큰 단가, AI 크레딧) | 1차(공식 문서) | https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing |
| GitHub Copilot 플랜(플랜별 포함 크레딧, 3.6절 참조) | 1차(공식) | https://github.com/features/copilot/plans |
| OpenCode × Copilot 마켓플레이스 안내(모델 가용성은 플랜·지역에 따름) | 1차(공식) | https://github.com/marketplace/opencode-copilot |
| opencode issue #42083 — Copilot 공급자 모델 0개 이슈 | 이슈 트래커(2차) | https://github.com/anomalyco/opencode/issues/42083 |

## 4-5. 확인하지 못한 것

1. 정량 효과: pstack 도입으로 결함률·리뷰 시간·slop 비율이 얼마나 개선됐다는 독립 측정치는 없습니다. "월 2,000~2,500 PR", "주 1만 회 사용"은 자기 보고입니다.
2. 영상 단어 수(3만/1.7만)의 산정 방식. 버전 차이로 보이나 확정 불가.
3. 클로드 코드 설치 경로가 2026-10-16 추가됐다는 날짜. 리포지토리 문서에는 절차만 있고 날짜 근거가 없습니다.
4. Copilot 플랜별 실제 노출 모델 목록. 공식 문서는 "플랜·정책에 따름"만 명시합니다. `/setup-pstack`이 세션에서 열거하는 것이 유일하게 정확한 방법입니다.
5. OpenCode 2.3.2 이상에서의 실제 모델 준수 여부. 포팅 문서: "명시 호출·라우팅은 2.2.5 합성 프로바이더로 테스트, 실모델 동작은 미검증, 2.3.2에서 에이전트 4개 등록만 확인."
6. pstack-claude의 OpenCode 설치 후 라우팅 실사용 후기. 이슈/PR #397로 OpenCode 2 지원이 추가된 것까지만 확인했습니다.
7. 영상별 정확한 조회수. 유튜브가 반올림해 표시하는 경우(예: "21만회")가 많아, 정확한 값은 3자 집계(RankTube·YouTube Data API 기반 통계 사이트)를 병기했습니다. 조회수는 계속 변합니다.
8. 같은 원저자 발표를 다룬 한국 영상끼리 팀 PR 수가 1만/1.1만/약 2만으로 갈립니다. 원 발표 슬라이드를 직접 확인하지 못해 어느 값이 정확한지 확정하지 않았습니다.
