---
tags: [task]
title: "{{제목: 동사로 시작하는 한 줄}}"
status: "open"
priority: "normal"
due: "{{YYYY-MM-DD}}"
scheduled: "{{YYYY-MM-DD}}"
projects: ["[[{{프로젝트명}}]]"]
contexts: ["work"]
---

<!--
사용법
1. 이 파일을 복사해 Tasks/<프로젝트명>/ 아래에 둡니다.
2. {{...}} 자리를 채웁니다.
3. due와 scheduled는 날짜를 모르면 그 줄을 통째로 지웁니다. 빈 문자열로 두지 마세요.
4. 아래 본문 세 섹션은 순서를 바꾸지 않습니다. TaskNotes가 아니라 사람이 읽기 위한 약속입니다.
5. status는 open / in-progress / done 중 하나만 씁니다.
6. priority는 low / normal / high 중 하나만 씁니다.
-->

## Context

- 왜 이 일이 생겼는지 1~3줄.
- 누가 왜 요청했는지. 결정이 있으면 결정 내용.
- 진행 중 바뀐 내용은 날짜를 앞에 붙여 한 줄로 추가합니다. 예: `- 2026-12-11: 마감 12-15로 변경 (김팀장 요청)`

## Source

- Teams: {{방 이름}} / {{YYYY-MM-DD HH:MM}} / "{{원문 인용}}"
- File: {{경로}} / {{변경 시각}}
- Meeting: {{회의명}} / {{YYYY-MM-DD}} / {{타임스탬프}}

## Checklist

- [ ] {{첫 번째 실제 행동}}
- [ ] {{두 번째 실제 행동}}
- [ ] {{완료 조건}}

---

## 채워진 예시 1 — Teams 논의에서 나온 Task

```markdown
---
tags: [task]
title: "결제 API 재시도 정책 확인"
status: "open"
priority: "high"
due: "2026-12-11"
projects: ["[[결제개편]]"]
contexts: ["work"]
---

## Context

- 결제 실패 시 재시도 횟수를 3회로 고정하기로 했다. 현재 코드의 실제 값을 확인해야 한다.
- 김팀장이 오늘까지 답을 요청했다. 배포 일정이 이 값에 걸려 있다.

## Source

- Teams: #payments-dev / 2026-12-11 09:42 / "@종두님 이거 오늘까지 확인 가능할까요?"
- File: /결제개편/API설계_v3.md / 2026-12-10 18:20

## Checklist

- [ ] RetryPolicy 클래스의 현재 재시도 횟수 확인
- [ ] 백오프 간격이 1·2·4초인지 확인
- [ ] 결과를 #payments-dev에 답장
```

## 채워진 예시 2 — 회의에서 나온 Task

```markdown
---
tags: [task]
title: "재시도 정책 문서 갱신"
status: "in-progress"
priority: "normal"
due: "2026-12-15"
scheduled: "2026-12-12"
projects: ["[[결제개편]]"]
contexts: ["work", "meeting"]
---

## Context

- 12-10 정기회의에서 재시도 3회, 백오프 1·2·4초로 확정했다. 문서가 아직 2회로 되어 있다.
- 종두님이 문서 정리를 맡았다.

## Source

- Meeting: 결제 정기회의 / 2026-12-10 / 00:12:40 "종두님이 문서 정리해 주세요"

## Checklist

- [ ] API설계_v3.md의 재시도 항목 수정
- [ ] 변경 이력에 12-10 회의 링크 추가
- [ ] 김팀장에게 검토 요청
```

## 필드 요약

| 필드 | 값 | 비고 |
|---|---|---|
| `tags` | `[task]` | TaskNotes가 Task로 인식하는 태그 |
| `title` | 한 줄 | 80자 이내, 동사로 시작 |
| `status` | `open` / `in-progress` / `done` | 세 값만 사용 |
| `priority` | `low` / `normal` / `high` | 세 값만 사용 |
| `due` | `YYYY-MM-DD` | 모르면 줄 삭제 |
| `scheduled` | `YYYY-MM-DD` | 시작 예정일이 다를 때만 |
| `projects` | `["[[프로젝트명]]"]` | 항상 배열, 폴더명과 일치 |
| `contexts` | `["work"]` | 회의 항목은 `"meeting"` 추가 |
