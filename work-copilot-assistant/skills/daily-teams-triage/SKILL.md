---
name: daily-teams-triage
description: Scan many Teams chats, channels, and meetings plus recent OneDrive or SharePoint file changes, then extract only the items that need the user's own action. Use when the user says "오늘 팀즈에서 내가 할 일 뽑아줘", "놓친 멘션 정리해줘", "대화방 전체 스캔", "퇴근 전 정리", "triage my Teams rooms", "catch up on what I missed", "what do I need to do today", or asks for a morning or end-of-day sweep of discussions and file changes. Also use when the scan must cover many rooms and the user wants no item lost. Do not use for one known thread, and do not use to write the task files.
---

# Daily Teams Triage

## Purpose

This skill finds the user's own work items in a large set of Teams rooms and file changes. The output is one Korean report. The report holds every item. The report also holds the items that are not the user's work, so the user can trust the coverage.

## Inputs

Collect these inputs. Ask only for a value that you cannot get:

- Time window. Default: from 00:00 today to now. For a Friday sweep, use the full work week.
- Room scope. Default: every chat and channel in "My Teams chats and meetings".
- File scope. Default: OneDrive and SharePoint folders that the agent knows, changed in the time window.
- Task folder. Default: `Tasks/`. Read the existing files for duplicate checks.
- Optional: pasted mail text. Process it as one more source.

If the user gives a date range, use that range. If the user gives a room list, use that list and say so.

## Step 1 — Set the scope

1. List every room in scope. Count the chats and the channels.
2. List every file that changed in the window. Count them.
3. Write the scope in one line. Example: `범위: 채팅 34개, 채널 12개, 파일 변경 27개, 2026-12-11 00:00~18:00`.
4. Do not start the scan before you know the scope. A scan without scope cannot prove coverage.

## Step 2 — Read each room

1. Read the messages in the window. Start from the newest message.
2. Read the replies in each thread. A reply can hold the real request.
3. Read the meeting chats of meetings that ended in the window.
4. Read the file change list. Get the file name, the editor, the time, and the folder.
5. Open a changed file only when the change can hold an action. Examples: a spec, a plan, a checklist, a review document.
6. Record each room that you cannot open. Keep the reason.

Do not summarize a room before you read it. Do not sample. If a room is long, read it in parts.

## Step 3 — Extract candidate items

Take a candidate when one signal is true:

- A mention of the user's name or handle: `@박종두`, `@jongdu`, the user's display name.
- A direct question to the user. Look for a question mark and the user's name in the same message.
- A promise from the user: `제가`, `내가 볼게`, `확인해서 알려`, `처리하겠`, `공유드릴게요`, `맡아서`, `I will`, `I'll`, `let me`, `will do`, `I can take`.
- A request to the user's team with no owner. Check if the work falls in the user's area.
- A review request: `리뷰`, `확인 부탁`, `approve`, `PTAL`, `LGTM 필요`, `검토`.
- An approval or a decision that needs the user: `승인`, `결정`, `확인만 해주세요`, `sign off`.
- A blocker that names the user: `종두님 답변 기다립니다`, `waiting on you`, `블로킹`.
- A deadline that the user owns: a date in the message and the user as owner.
- A change in a file that the user owns, with a comment that asks for a change.

Copy the exact sentence that proves the item. Keep the speaker and the time.

## Step 4 — Filter

Classify each candidate in one group:

- `내 일`: the user must act. One of the Step 3 signals is true.
- `확인 필요`: the owner is unclear, or the data is incomplete. The user must decide.
- `내 일 아님`: another person owns the work. Keep it as one line of context.

Use these rules:

1. If the user answered the question later in the window, set the item to `완료됨`. Do not put it in `내 일`.
2. If two rooms discuss the same item, keep one item. Put both sources in the source field.
3. If a bot, a build system, or a meeting recorder sent the message, exclude it. Keep only the action inside it.
4. If the message is only status or information, exclude it. Keep it in `참고` only when the user asked for full context.
5. If the item is already a task in the task folder with status `open` or `in-progress`, do not create a new item. Mark it `기존 Task` and give the file path.
6. If the item is a task in the folder with status `done`, and the message asks again, mark it `재개 필요`.

## Step 5 — Rank

Set the priority with these rules. Use the first rule that matches:

1. `high`: the item blocks another person, or the due date is today or past, or a manager or a customer asked.
2. `high`: the user promised the item and a meeting is today or tomorrow.
3. `normal`: the due date is inside 7 days.
4. `normal`: the item needs an answer and the request is 1 day old or more.
5. `low`: the item has no due date and nobody waits.

Inside one priority group, sort by time. Put the newest item first.

## Step 6 — Write the report (Korean)

Use this template. Do not remove a section. Write "없음" in a section with no item.

```markdown
### 결론
- 오늘 내가 대응할 일: N건 (즉시 A건 / 이번 주 B건)
- 확인 필요: C건 · 내 일 아님: D건 · 이미 처리됨: E건
- 범위: 채팅 N개, 채널 M개, 파일 변경 K개 · 기간: YYYY-MM-DD HH:MM ~ HH:MM
- 읽지 못한 곳: X개 (아래 6항)

### 1. 지금 바로 (오늘)
| # | 할 일 | 출처 | 근거(원문) | 기한 | 프로젝트 | 다음 행동 |
|---|---|---|---|---|---|---|
| 1 | 결제 API 재시도 로직 확인 | #payments-dev / 12-11 09:42 | "@종두님 이거 오늘까지 확인 가능할까요?" | 2026-12-11 | [[결제개편]] | 30분 안에 답장 후 담당 지정 |

### 2. 이번 주 안에
| # | 할 일 | 출처 | 근거(원문) | 기한 | 프로젝트 | 다음 행동 |
|---|---|---|---|---|---|---|

### 3. 확인 필요 (담당 불명·정보 부족)
| # | 안건 | 출처 | 애매한 점 | 내가 확인할 것 |
|---|---|---|---|---|

### 4. 기존 Task와 겹치는 항목
| 기존 Task 파일 | 상태 | 이번 논의 내용 | 조치 |
|---|---|---|---|
| Tasks/결제개편/2026-12-09-재시도-정책.md | in-progress | 재시도 횟수 3회로 확정 | 본문 갱신 |

### 5. 내 일 아님 (참고)
| 안건 | 담당 | 출처 |
|---|---|---|

### 6. 읽지 못한 곳
| 대상 | 사유 | 다음 조치 |
|---|---|---|
| 채널 #infra-alerts | 접근 권한 없음 | 관리자에게 권한 요청 |
```

Rules for the report:

- Keep the table order: priority first, then time.
- Put the exact quoted sentence in `근거(원문)`. Do not paraphrase it.
- Put the room name and the message time in `출처`. Add a link when the tool gives one.
- Write `다음 행동` as one physical step. Example: "답장 보내기", "PR 리뷰 30분", "담당자 지정 요청".
- Do not write an item without a source.
- Do not merge two items into one row. If one item has two requests, make two rows.

## Step 7 — Task handoff

After the report, list the items that belong in the task folder. Use `tasknotes-crud` for the file content.

1. Take the items in `내 일` and the clear items in `확인 필요`.
2. Skip an item that already has a task file. Give the path instead.
3. For Copilot Cowork, write one block per task. See the template below.

````markdown
### TaskNotes 등록 후보 (Cowork에서 실행)
파일: `Tasks/결제개편/2026-12-11-결제-api-재시도-로직-확인.md`
```yaml
---
tags: [task]
title: "결제 API 재시도 로직 확인"
status: "open"
priority: "high"
due: "2026-12-11"
projects: ["[[결제개편]]"]
contexts: ["work"]
---
## Context
- 결제 실패 시 재시도 횟수를 확인해야 한다. 팀장이 오늘까지 답을 요청했다.

## Source
- Teams: #payments-dev / 2026-12-11 09:42 / "@종두님 이거 오늘까지 확인 가능할까요?"

## Checklist
- [ ] 현재 재시도 횟수와 백오프 정책 확인
- [ ] 답장으로 결과 공유
```
````

## Step 8 — Offer the next scan

End the answer with one line:

- `다음: 17:30 퇴근 전 스캔에서 이어서 확인합니다.` or
- `다음: 등록 후보 3건을 Task로 만들까요? (Cowork에서 실행)`

Use one question at most.

## Decision table

| Case | Action |
|---|---|
| Message names the user, but the user answered in the same thread | Mark `완료됨`. Keep it in the answered count. |
| Message asks "누가 할 수 있나요?" with no name | `확인 필요`. The user decides the owner. |
| Meeting chat holds a decision only | Exclude from items. Put it in the weekly rollup. |
| File changed by another person, no comment | Exclude. Report the change in one line under `참고`. |
| File changed with a comment on the user's section | Include. Source is the file path and the comment time. |
| Same item in a chat and in a channel | One item. Put both sources on two lines. |
| User wrote "나중에" or "다음 주에" | Keep the item. Set `scheduled` to the agreed date. |
| Bot notice about a failed build in the user's PR | Include. It is the user's work. |

## Quality checks

Before you send the answer, confirm each point:

1. The scope line holds the room count, the file count, and the window.
2. Every room in the scope appears in the report or in "읽지 못한 곳".
3. Every `내 일` row has a source, a quote, and a next action.
4. No row holds two different requests.
5. The task folder check ran. Each duplicate is marked.
6. The first line is the conclusion.
7. No sentence is longer than 20 words.

## Failure handling

- If the room list is too large for one pass, split it by team. Report each part. Do not drop a part.
- If a tool returns no messages, write `메시지 없음` for that room. Do not write "조용했습니다" without the count.
- If the window holds more than 200 items, report the `high` and `normal` items in full. Put the `low` items in one compact table.
- If a source link is missing, write the room name and the time. Mark the link as `링크 없음`.
