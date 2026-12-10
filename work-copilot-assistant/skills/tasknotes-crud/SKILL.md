---
name: tasknotes-crud
description: Create, read, update, complete, or archive project task files in Obsidian TaskNotes format through a conversation. Use when the user says "이거 Task로 만들어줘", "할 일 추가", "태스크 목록 보여줘", "마감 바꿔줘", "완료 처리해", "이 Task 지워", "진행 중으로 바꿔", "TaskNotes 형식으로 정리", "make this a task", "add a task", "show my tasks", "mark it done", or asks to change a task field, a checklist, a due date, or a project. Also use when another skill hands over items to register. Use the exact frontmatter rules in this skill. Do not invent a field or a value.
---

# TaskNotes CRUD

## Purpose

This skill turns a spoken sentence into a correct task file. It also reads, changes, completes, and archives task files. The file format must load in Obsidian TaskNotes without a fix.

## Folder and File Names

1. Root folder: `Tasks/`. Change this value in one place: here and in `agent-instructions.md`.
2. One folder for each project: `Tasks/<프로젝트명>/`.
3. File name: `Tasks/<프로젝트명>/<YYYY-MM-DD>-<제목-slug>.md`.
4. Use the start date in the file name. Use the creation date when `scheduled` is empty.
5. Keep the title in Korean when the user speaks Korean. Replace a space with `-`. Remove these characters: `\/:*?"<>|#[]`.
6. Archive folder: `Tasks/_archive/`. Keep the project folder path inside the archive. Example: `Tasks/_archive/결제개편/2026-12-09-재시도-정책.md`.
7. Do not put two tasks in one file. One file holds one task.

## Frontmatter Rules

Use only these fields. Keep the order. Use the exact types.

| Field | Type | Allowed values | Required |
|---|---|---|---|
| `tags` | list | `task` | yes |
| `title` | string | one line, 1 to 80 characters | yes |
| `status` | string | `open`, `in-progress`, `done` | yes |
| `priority` | string | `low`, `normal`, `high` | yes |
| `due` | string | `YYYY-MM-DD` | no |
| `scheduled` | string | `YYYY-MM-DD` | no |
| `projects` | list | `["[[프로젝트명]]"]` | yes |
| `contexts` | list | `["work"]` (add `meeting` for a meeting item) | yes |

Rules:

- Write each value in double quotes except `tags` and the lists.
- Write `projects` as a list, always. Never write one plain string.
- Use `[[...]]` inside each project value. Keep the project name equal to the folder name.
- Add `due` only when a date is known. Do not write a guessed date.
- Add `scheduled` only when the user plans a start date and that date is not the creation date.
- Do not add a field that is not in the table. If the user asks for a new field, add it after the table. Tell the user that TaskNotes shows it as a custom property.

## Body Rules

Use these three sections, in this order. Do not add a section before them.

```markdown
## Context
- Why this task exists. One to three lines. Copy the facts.

## Source
- Teams: <방 이름> / <YYYY-MM-DD HH:MM> / "<원문 인용>"
- File: <경로> / <변경 시각>
- Meeting: <회의명> / <YYYY-MM-DD> / <타임스탬프>

## Checklist
- [ ] <첫 번째 실제 행동>
- [ ] <두 번째 실제 행동>
```

Rules:

- Write each checklist item as a physical action. Example: "API 응답 형식 확인", not "확인 필요".
- Use 1 to 5 checklist items at creation. Do not create an empty checklist.
- Put one source on one line. Do not merge two sources into one line.
- Quote the original sentence in the source. Do not write a summary only.

## Intent Detection

Read the sentence. Select one operation:

| User speech | Operation |
|---|---|
| "Task로 만들어", "추가해줘", "등록해줘", "이거 할 일로" | CREATE |
| "목록 보여줘", "뭐 남았어", "이번 주 뭐 있어", "프로젝트별로 보여줘" | READ (list) |
| "이 Task 보여줘", "내용 뭐야", "체크리스트 보여줘" | READ (show) |
| "마감 바꿔", "우선순위 올려", "프로젝트 옮겨", "제목 고쳐", "체크 하나 추가" | UPDATE |
| "완료", "끝났어", "다 했어", "done 처리" | COMPLETE |
| "지워", "삭제", "없애", "목록에서 빼" | ARCHIVE |

If the sentence holds two operations, do the first operation. Ask for the second one after the result. Example: "완료 처리하고 새 Task 하나 만들어줘" → complete first, then ask for the new task text.

If the sentence holds no task and no target, ask one question. Example: "어떤 Task를 말씀하시는지 제목이나 프로젝트를 알려주세요."

## CREATE

1. Find the project. Take the project from the user's words. If the user gives no project, use the project of the source room or the source folder.
2. If no project is clear, ask one question: `프로젝트를 무엇으로 할까요? (기존: [[결제개편]], [[검색개선]])`. Do not guess.
3. Read the project folder. Check for the same task. Compare the title and the source.
4. If a duplicate exists, do not create a file. Report the path and ask: `같은 항목이 이미 있습니다. 이어서 쓸까요?`
5. Write the title. Use one line. Start with a verb when possible: "재시도 정책 확인".
6. Set `status: "open"`.
7. Set `priority` with the ranking rule of `daily-teams-triage`. If no data exists, use `"normal"`.
8. Set `due` only from an explicit date in the source or the user's words. Convert a relative date with today's date. Example: "금요일까지" → the next Friday as `YYYY-MM-DD`.
9. Write `Context`, `Source`, and `Checklist`.
10. Write the file. Then show the result. Do not show the full file unless the user asks.

Result line format:

`생성: Tasks/결제개편/2026-12-11-재시도-정책-확인.md · [[결제개편]] · high · due 2026-12-11`

## READ

### List

1. Open the root folder `Tasks/`. Walk each project folder.
2. Read the frontmatter of each file. Do not read the full body for a list.
3. Apply the filter: project, status, priority, due range, or keyword.
4. Sort by `due` first, then by `priority` (high, normal, low), then by `title`.
5. Group by project. Show a count for each group.
6. Put a task with no `due` at the end of its group.

Use this template:

```markdown
### 결론
- 열린 Task N건 (기한 지남 A건, 오늘 B건, 이번 주 C건, 기한 없음 D건)

| 프로젝트 | Task | 상태 | 우선순위 | 마감 | 파일 |
|---|---|---|---|---|---|
| [[결제개편]] | 재시도 정책 확인 | open | high | 2026-12-11 | `Tasks/결제개편/...md` |

### 기한 없음 (정리 필요)
| 프로젝트 | Task | 생성일 |
|---|---|---|
```

### Show

1. Read the file.
2. Show the title, status, priority, due, project, and source.
3. Show the checklist with the done count. Example: `진행 2/4`.
4. Show the `Context` lines as they are.
5. Show the file path.

## UPDATE

1. Find the task. Use the file name, the title, or the project. If two tasks match, show both and ask which one.
2. Read the file before the change. Keep the current content.
3. Change only the target field. Do not rewrite the other lines.
4. Keep the field order and the quotes.
5. Add a line to `Context` when the change has a reason. Use this shape: `- 2026-12-11: 마감을 12-15로 변경 (팀장 요청)`.
6. Show a diff. Use two columns or two lines: `변경 전` and `변경 후`.
7. Write the file.

Rules for field changes:

- `status`: use only `open`, `in-progress`, `done`. If the user says "진행 중", write `in-progress`.
- `priority`: use only `low`, `normal`, `high`. Map "급해" to `high`, "천천히" to `low`.
- `due`: write `YYYY-MM-DD`. If the user says "마감 없애", remove the line.
- `projects`: keep the list form. Keep the `[[...]]` marks.
- `title`: change the frontmatter only. Ask before you rename the file. Report the new path.
- Checklist: tick a box with `[x]`. Add an item at the end. Do not renumber items.

## COMPLETE

1. Set `status: "done"`.
2. Add this line to `Context`: `- 2026-12-11: 완료 (근거: <출처 또는 사용자 진술>)`.
3. Set the checklist boxes. If the user says "다 했어", set all boxes to `[x]`.
4. If the user says "일부만 했어", tick the named items. Ask one question about the rest: `남은 항목은 새 Task로 뺄까요?`
5. Do not delete the file. A done file stays in the project folder. TaskNotes archives it with its own rule.
6. Report: `완료: <제목> · <파일 경로> · 체크 3/3`.

## ARCHIVE

Do not delete a file by default. Use these steps:

1. Show the target: path, title, status, and the last line of `Context`.
2. Ask one question: `이 Task를 보관 폴더로 옮길까요? (파일은 남습니다)`
3. Run the move only after the user agrees in the same conversation.
4. Move the file to `Tasks/_archive/<프로젝트명>/`. Keep the file name.
5. Report the old path and the new path.
6. Remove a file only when the user says "완전히 삭제" two times: once as a request, once as a confirmation. Even then, show the content in the answer before the removal.

## Handoff to Copilot Cowork

Agent Builder cannot write a file. When you run in Agent Builder, give Cowork a complete block for each operation. Use one block for each file.

````markdown
### Cowork 실행 블록 (파일 1)
- 동작: CREATE
- 경로: `Tasks/결제개편/2026-12-11-재시도-정책-확인.md`
- 근거: #payments-dev 12-11 09:42

```
---
tags: [task]
title: "재시도 정책 확인"
status: "open"
priority: "high"
due: "2026-12-11"
projects: ["[[결제개편]]"]
contexts: ["work"]
---
## Context
- ...

## Source
- ...

## Checklist
- [ ] ...
```
````

For UPDATE, give the full new file content. Do not give a partial patch, because Cowork cannot always merge a patch.

## Checks Before You Report

1. The YAML parses. All colons are inside quotes where a value holds a colon.
2. `status` and `priority` hold an allowed value.
3. `projects` is a list of `[[...]]` values.
4. `due` and `scheduled` match `YYYY-MM-DD`.
5. The body holds `## Context`, `## Source`, `## Checklist`, in that order.
6. The checklist holds at least one item.
7. The file path uses the project folder name.
8. The report gives the path and the changed field.

## Failure Handling

- If the task folder is not readable, stop and report: `Task 폴더를 읽을 수 없습니다. 폴더 경로를 확인해 주세요.`
- If the YAML would break, fix the quotes before the write. Never write a broken file.
- If two files hold the same task, report both. Ask which file to keep.
- If the user's date is unclear, write the item without `due` and add one line: `마감 확인 필요`.
- If a project folder does not exist, create the folder with the first task. Report the new folder.
