# 회사 업무 비서 스킬 묶음 (Microsoft 365 Copilot)

회사 Microsoft 365 Copilot에서 쓰는 업무 비서 묶음입니다. Teams 대화방과 파일 변경에서 **내가 직접 해야 할 일만** 건져 올리고, Obsidian TaskNotes 형식의 프로젝트별 Markdown Task로 관리하고, 회의록을 빠짐없이 쓰고, 마감·방치 항목을 계속 챙깁니다.

- 대상: Microsoft 365 Copilot (Agent Builder + Copilot Cowork + Scheduled tasks)
- 메일 연동: **사용하지 않습니다.** Outlook 읽기·발송을 전제로 만들지 않았습니다.
- Copilot Studio 유료 크레딧: **사용하지 않습니다.**
- Task 형식: Obsidian TaskNotes 호환 Markdown + YAML frontmatter
- 작성 규칙: 영문 지침·스킬 본문은 ASD-STE100 제어 영어, 사용자에게 보이는 출력은 한국어(짧은 단문·결론 먼저·누락 없음)

## 1. 왜 이렇게 나눴나

회사 환경에는 제약이 세 개 있습니다. 이 묶음은 그 제약에 맞춰 역할을 나눴습니다.

| 제약 | 결과 | 이 묶음의 대응 |
|---|---|---|
| Copilot Studio 크레딧 없음 | Studio 자율 트리거·커넥터 사용 불가 | Agent Builder + Cowork + 예약 작업만 사용 |
| Outlook 메일 연동 불가 | 메일을 읽거나 보낼 수 없음 | Teams·회의·파일만 스캔. 메일은 사용자가 붙여 넣은 글만 처리 |
| Agent Builder는 파일을 쓰지 못함 | Task 파일을 직접 만들 수 없음 | Agent Builder는 초안·추리기, Cowork는 실제 파일 생성·수정 |

역할 분담:

- **Agent Builder (상시 질의)**: 내 Teams 채팅·회의 + Task 폴더를 지식으로 연결. 질문에 답하고, 할 일을 추리고, 회의록과 Task 초안을 만듭니다. 추가 크레딧이 들지 않습니다.
- **Copilot Cowork (실행)**: 동기화된 OneDrive 폴더 안의 `.md` 파일을 실제로 만들고, 고치고, 완료 처리합니다. Agent Builder가 넘긴 "Cowork 실행 블록"을 그대로 실행합니다.
- **Scheduled tasks (자동 점검)**: 매일 08:30, 매일 17:30, 금요일 16:00에 같은 절차를 자동으로 돌립니다.

## 2. 폴더 구조

```
work-copilot-assistant/
├─ README.md                  이 파일 (사용 안내)
├─ KO-GUIDE.md                영문 지침·스킬의 한국어 해설과 수정 가이드
├─ agent-instructions.md      Agent Builder Instructions 칸에 붙여 넣는 본체 지침 (8,000자 이하)
├─ scheduled-prompts.md       예약 작업 3종 프롬프트 (08:30 / 17:30 / 금 16:00)
├─ templates/
│  └─ tasknote-template.md    TaskNotes 템플릿 + 채워진 예시 2개
├─ skills/
│  ├─ daily-teams-triage/SKILL.md       하루치 Teams·파일 스캔 → 내 할 일만 추리기
│  ├─ tasknotes-crud/SKILL.md           Task 파일 생성·조회·수정·완료·보관
│  ├─ meeting-minutes-full/SKILL.md     회의 전문 → 빠짐없는 회의록 + 내 할 일
│  ├─ backlog-nag-radar/SKILL.md        마감·방치 레이더, 1순위 행동 제시
│  ├─ bilingual-ste-brief/SKILL.md      결론 우선 한영 브리프·번역·미팅 준비
│  └─ weekly-project-rollup/SKILL.md    프로젝트별 주간 완료·이월·위험 리캡
├─ dist/                      업로드용 zip (개별 6개 + 통합 1개)
├─ verify.py                  규격 검증 스크립트
└─ VALIDATION.md              검증 결과 기록
```

Task 파일은 이 묶음 안이 아니라 회사 OneDrive의 `Tasks/` 폴더에 생깁니다. Obsidian은 같은 폴더를 vault로 엽니다.

## 3. 적용 순서

### 3-1. Agent Builder (10분)

1. Microsoft 365 Copilot에서 **에이전트 만들기(Agent Builder)** 를 연다.
2. 이름: `업무 비서`. 설명: `Teams·파일에서 내 할 일을 추리고 Task와 회의록을 관리한다`.
3. **지침(Instructions)** 칸에 `agent-instructions.md` 내용을 전부 붙여 넣는다. 8,000자 제한이 있으니 일부만 넣지 말고 파일 전체를 넣는다.
4. **지식(Knowledge)** 에 두 가지를 연결한다.
   - `My Teams chats and meetings` (내 채팅·회의 전체)
   - Task 폴더: OneDrive/SharePoint의 `Tasks` 폴더 링크
5. **스킬(Skills)** 에서 `dist/` 의 zip 6개를 하나씩 업로드한다. 에이전트당 최대 8개이므로 6개는 여유가 있다.
6. 테스트 질문 3개로 확인한다.
   - `오늘 내가 해야 할 일만 뽑아줘`
   - `Tasks 폴더에서 마감 지난 것 보여줘`
   - `이 Task 완료 처리해줘: 재시도 정책 확인`

zip 업로드가 막히면 스킬 없이도 동작합니다. 지침에 스킬 선택 규칙이 들어 있어서, 스킬이 없으면 같은 절차를 지침만으로 수행합니다. 다만 출력 표가 조금 단순해집니다.

### 3-2. Copilot Cowork (파일 실행, 5분)

1. Copilot Cowork에서 **Customize > Skills > Add > Upload** 를 찾는다. (메뉴 이름은 테넌트 버전에 따라 다를 수 있습니다. `Skills`와 `Upload` 항목을 찾으면 됩니다.)
2. 같은 zip 6개를 올린다. 또는 `SKILL.md` 단일 파일을 올린다.
3. Cowork가 접근할 폴더를 확인한다. OneDrive에 동기화된 `Tasks/` 폴더여야 한다.
4. Agent Builder가 준 `Cowork 실행 블록`을 붙여 넣어 파일 생성을 시험한다.
5. 생성된 파일을 Obsidian에서 연다. frontmatter가 TaskNotes 속성으로 보이면 성공이다.

Cowork는 사용량 한도가 있습니다. 그래서 **파일을 실제로 쓰는 순간에만** 씁니다. 추리기·요약·회의록은 Agent Builder에서 끝내고, Cowork에는 완성된 파일 내용만 넘깁니다.

### 3-3. Scheduled tasks (5분)

1. `scheduled-prompts.md` 의 프롬프트 1을 붙여 넣고 한 번 실행해 결과를 본다.
2. 결과가 정상이면 같은 입력창에서 `Schedule this` 를 선택한다.
3. 매일 08:30, 이름 `아침 점검` 으로 저장한다.
4. 프롬프트 2를 매일 17:30 `퇴근 전 스캔`, 프롬프트 3을 금요일 16:00 `주간 리캡` 으로 저장한다.
5. 시간대가 `Asia/Seoul` 인지 확인한다.

## 4. 스킬 6개

| 스킬 | 언제 쓰나 (말로 하면) | 하는 일 | 출력 |
|---|---|---|---|
| `daily-teams-triage` | "오늘 팀즈에서 내가 할 일 뽑아줘", "놓친 멘션 정리" | 방 전체와 파일 변경을 읽고 내 일·확인 필요·내 일 아님으로 분류 | 결론 → 지금 바로 → 이번 주 → 확인 필요 → 등록 후보 |
| `tasknotes-crud` | "이거 Task로", "완료 처리", "마감 바꿔" | TaskNotes 파일 생성·조회·수정·완료·보관 | 파일 경로와 바뀐 필드, Cowork 실행 블록 |
| `meeting-minutes-full` | "회의록 써줘", "녹취록 정리" | 전문을 안건별로 나눠 결정·근거·수치·미결을 모두 기록 | 결론 3줄 → 안건별 → 결정표 → 내 할 일 → 미결 |
| `backlog-nag-radar` | "뭐부터 해야 돼", "밀린 거 있어" | 기한 지남·오늘·임박·방치·기한 없음으로 분류 | 1순위 행동 1개 + 표 |
| `bilingual-ste-brief` | "한영으로 요약", "영어로 다듬어" | 결론 우선 한영 브리프, STE 스타일 번역, 미팅 전 5분 준비 | 결론 → 핵심(KO) → Key points(EN) → 바로 쓸 영어 |
| `weekly-project-rollup` | "주간 정리", "프로젝트별 리캡" | 프로젝트별 완료·진행·신규·이월·지연 집계 | 요약표 → 프로젝트별 상세 → 결정 → 다음 주 |

## 5. Task 파일 규칙

- 위치: `Tasks/<프로젝트명>/<YYYY-MM-DD>-<제목>.md`
- 보관: `Tasks/_archive/<프로젝트명>/` (삭제 대신 이동)
- frontmatter: `tags: [task]`, `title`, `status`(open/in-progress/done), `priority`(low/normal/high), `due`, `scheduled`, `projects: ["[[프로젝트명]]"]`, `contexts: ["work"]`
- 본문: `## Context` → `## Source` → `## Checklist` 순서 고정
- `## Source` 에는 방 이름·시각·원문 인용을 한 줄에 하나씩 적습니다. 나중에 "왜 이 일이 생겼는지"를 되짚는 유일한 근거입니다.

자세한 예시는 `templates/tasknote-template.md` 에 있습니다.

## 6. 하루 운영 리듬

| 시각 | 무엇이 오나 | 사용자가 할 일 |
|---|---|---|
| 08:30 | 오늘 마감, 기한 지남, 어제 온 요청, 오늘 회의 준비 | 1순위 하나만 시작 |
| 낮 | 필요할 때 직접 질문 ("이거 Task로") | 말로 지시, 결과만 확인 |
| 17:30 | 오늘 하루 스캔, 내 대응 필요, 등록 후보 | 후보 중 실제 필요한 것만 등록 |
| 금 16:00 | 프로젝트별 주간 리캡, 위험·이월 | 다음 주 3건 확정 |

## 7. 메일이 연결되지 않는 환경에서

- 메일을 읽으려는 프롬프트를 쓰지 마세요. 실패하거나 추측이 섞입니다.
- 메일에서 온 요청은 **본문을 복사해 붙여 넣고** 이렇게 말합니다: `이 메일 내용을 오늘 스캔에 포함해줘. 프로젝트는 [[결제개편]]이야.`
- 메일 답장은 비서가 보내지 않습니다. 초안만 받아서 직접 보냅니다.
- 자주 오는 메일 형태(배포 공지, 승인 요청)는 `templates/` 에 붙여넣기용 메모로 따로 두면 매번 설명하지 않아도 됩니다.

## 8. OneDrive + Obsidian + TaskNotes 연결 팁

1. 회사 OneDrive에 `Tasks` 폴더를 만든다. Obsidian vault를 그 폴더의 상위(또는 같은) 폴더로 연다.
2. Obsidian에서 **TaskNotes** 플러그인을 설치하고, 설정에서 Tasks 폴더를 `Tasks` 로 맞춘다. 속성 이름이 이 묶음과 같아야 한다(`status`, `priority`, `due`, `scheduled`, `projects`, `contexts`).
3. PC와 휴대폰에서 같은 vault를 연다. OneDrive 동기화가 끝난 뒤 Obsidian을 열어야 충돌이 적다.
4. 충돌 파일(`...conflict...`)이 생기면 최신 내용을 골라 하나로 합친다. 그 전에 Cowork에 다시 쓰기를 시키지 않는다.
5. TaskNotes 기본 속성 이름을 바꿨다면 `agent-instructions.md` 8항과 각 스킬의 frontmatter 표를 같은 이름으로 고친다. 한 곳만 고치면 파일이 Task로 인식되지 않는다.
6. Obsidian이 없는 자리에서는 OneDrive 웹에서 `.md` 를 열어 읽기만 해도 된다. frontmatter는 텍스트로 보인다.

## 9. 커스터마이징 포인트

| 바꾸고 싶은 것 | 고칠 파일 | 고칠 곳 |
|---|---|---|
| Task 폴더 경로 | `agent-instructions.md`, `tasknotes-crud/SKILL.md`, `scheduled-prompts.md` | `Tasks/` 표기 전체 (파일 3개) |
| 프로젝트 이름 규칙 | `tasknotes-crud/SKILL.md` | 폴더·파일 이름 규칙 |
| "내 일" 판정 기준 | `agent-instructions.md` 5항 | 포함·제외 조건 |
| 우선순위 기준 | `daily-teams-triage/SKILL.md` Step 5 | high/normal/low 규칙 |
| 방치 기준(7일 → 3일) | `backlog-nag-radar/SKILL.md` Step 1 | `idle` 행의 일수 |
| 출력 언어(영어 보고) | `agent-instructions.md` 7항 | "Write every user-facing answer in Korean" |
| 예약 시각 | `scheduled-prompts.md` | 각 프롬프트 제목과 등록 시각 |

수정 뒤에는 `python3 verify.py` 를 돌려 글자 수와 형식을 다시 확인하세요.

## 10. 검증

`python3 verify.py` 가 다음을 확인합니다.

1. `agent-instructions.md` 가 8,000자(공백 포함) 이하인지
2. 6개 `SKILL.md` 의 frontmatter에 `name`·`description` 이 있고, `name` 이 폴더명과 같은지, 20,000자 미만인지
3. 6개 개별 zip의 **루트 바로 아래**에 `SKILL.md` 가 있는지
4. 통합 zip이 만들어졌고 필수 파일을 담고 있는지
5. TaskNotes frontmatter 값이 허용값인지(스킬 안 예시 기준)

마지막 실행 결과는 `VALIDATION.md` 에 있습니다.

## 11. 문제가 생기면

| 증상 | 원인 | 조치 |
|---|---|---|
| 스킬 업로드가 거부된다 | zip 안에 상위 폴더가 한 겹 더 있음 | `dist/` 의 zip을 그대로 올린다. 직접 압축하지 않는다 |
| 에이전트가 스킬을 안 쓴다 | `description` 이 짧아 상황이 안 맞음 | 지침 4항에 스킬 이름을 직접 말해 호출한다 |
| Task 파일이 TaskNotes에 안 보인다 | frontmatter 속성 이름이 다름 | 8-5항을 확인한다 |
| 표가 중간에 잘린다 | 출력 길이 제한 | "한 화면" 요청을 빼고, 낮은 우선순위를 접어 달라고 한다 |
| 같은 일이 매일 다시 올라온다 | Task 폴더를 읽지 못함 | 지식 소스에 `Tasks` 폴더가 연결됐는지 확인한다 |
| 회의록에서 안건이 빠진다 | 전문을 일부만 붙여넣음 | 전문 전체를 넣고, "안건 수를 세어 표시해줘"를 덧붙인다 |

## 12. 파일 목록

| 파일 | 용도 |
|---|---|
| `README.md` | 이 안내서 |
| `KO-GUIDE.md` | 영문 지침·스킬의 한국어 해설, 규칙별 수정 방법 |
| `agent-instructions.md` | Agent Builder Instructions 붙여넣기용 |
| `scheduled-prompts.md` | 예약 작업 3종 |
| `templates/tasknote-template.md` | TaskNotes 템플릿과 예시 |
| `skills/*/SKILL.md` | 스킬 6개 원본 |
| `dist/*.zip` | 업로드용 패키지 |
| `verify.py` | 검증 스크립트 |
| `VALIDATION.md` | 검증 결과 |
