---
name: backlog-nag-radar
description: Check the task folder for late, due-soon, idle, and ownerless tasks, then name the single first action for today. Use when the user says "뭐부터 해야 돼", "밀린 거 있어?", "마감 임박한 거", "방치된 Task", "오늘 뭐 해야 하지", "할 일 점검", "what should I do first", "what is overdue", "check my backlog", or when a morning or evening routine needs a deadline check. Also use when the user asks for a short list of priority actions. Do not use to create new tasks, and do not use to write minutes.
---

# Backlog Nag Radar

## Purpose

The user forgets tasks. This skill finds the tasks that time is about to damage. The output is one short Korean page. The page names one first action and shows the rest in order.

The skill does not shame the user. The skill removes the load of a decision.

## Inputs

- Task folder: `Tasks/`. Read each project folder and each file.
- Today's date and the current local time.
- Optional: Teams activity for the last 7 days. Use it to find a task that is already done but still open.
- Optional: the user's focus hour. Default: now.

Read the frontmatter of each file first. Read the body only for a task you will put in the answer.

## Step 1 — Compute the buckets

Use today's date as `T`. Use `status` and `due` from each file. Do not use the file name as the date source.

| Bucket | Rule |
|---|---|
| `late` | `status` is not `done`, and `due` < T |
| `today` | `status` is not `done`, and `due` = T |
| `soon` | `status` is not `done`, and `due` is T+1 to T+3 |
| `idle` | `status` is `in-progress`, and the last change is 7 days old or more |
| `empty_due` | `status` is `open`, `due` is empty, and the file is 14 days old or more |
| `no_action` | the title holds no verb and no object, or the checklist is empty |
| `done_but_asked` | `status` is `done`, and a Teams message in the last 7 days asks for the same work |
| `stale_check` | a checklist holds one item that stayed open for 14 days or more |

For `idle` and `empty_due`, get the last change time from `dateModified` in the frontmatter. If the file has no `dateModified`, use the file modification time. If neither value exists, put the task in `idle` only when the file name date is 7 days old or more, and write `(파일 시각 기준)`.

## Step 2 — Score each task

Use this score. Higher is more urgent.

| Condition | Score |
|---|---|
| `late` and `priority: high` | 100 |
| `late` and `priority: normal` | 80 |
| `today` and `priority: high` | 85 |
| `today` and `priority: normal` | 65 |
| `late` and `priority: low` | 55 |
| `soon` and `priority: high` | 50 |
| `idle` and `priority: high` | 45 |
| `soon` and `priority: normal` | 35 |
| `idle` and `priority: normal` | 25 |
| `done_but_asked` | 30 |
| `empty_due` and `priority: high` | 20 |
| `empty_due` and `priority: normal` | 10 |
| `no_action` | 5 |
| others | 1 |

Add 10 points when another person waits on the task. Subtract 5 points when the task has no source. Never go below 0.

Sort by score. On a tie, sort by `due`, then by the older file.

## Step 3 — Pick the first action

1. Take the top task.
2. Write one physical next step. Use a verb. Keep it inside 30 minutes of work.
3. Name the smallest complete unit. Example: "답장 초안 3줄 쓰기", not "결제 개편".
4. If the task is blocked, write the unblock step first. Example: "김팀장에게 재시도 횟수 확인 메시지 1줄".
5. If the top task is too large for 30 minutes, split it. Keep the original task. Show the first part.

## Step 4 — Write the radar (Korean)

```markdown
### 결론
- 지금 1순위: **<Task 제목>** — <다음 행동> (30분)
- 오늘 처리 권장: N건 · 기한 지남 A건 · 오늘 마감 B건 · 방치 C건
- 전체 열린 Task: M건 (프로젝트 K개)

### 1. 지금 (30분)
**<Task 제목>** · [[프로젝트]] · high · 마감 2026-12-09 (2일 지남)
- 다음 행동: <한 가지 실제 행동>
- 근거: <출처 한 줄>
- 막힌 지점: <있으면 기재, 없으면 "없음">
- 끝내는 기준: <무엇이 되면 완료인지>

### 2. 오늘 안에
| # | Task | 프로젝트 | 마감 | 다음 행동 | 예상 |
|---|---|---|---|---|---|
| 1 | 재시도 정책 확인 | [[결제개편]] | 2026-12-11 | 답장 3줄 | 10분 |
| 2 | 테스트 케이스 표 검토 | [[검증자동화]] | 2026-12-11 | 상위 10건만 확인 | 30분 |

### 3. 기한 지남 (정리 필요)
| # | Task | 프로젝트 | 마감 | 지난 날 | 조치 제안 |
|---|---|---|---|---|---|
| 1 | 배포 체크리스트 갱신 | [[릴리스]] | 2026-12-05 | 6일 | 새 마감 12-12 또는 보관 |

### 4. 방치 (in-progress 7일 이상)
| # | Task | 마지막 변경 | 멈춘 이유(추정 금지) | 재개 첫 단계 |
|---|---|---|---|---|

### 5. 기한 없음 (14일 이상)
| # | Task | 프로젝트 | 만든 날 | 제안 |
|---|---|---|---|---|

### 6. 판단 필요
| # | Task | 문제 | 필요한 결정 |
|---|---|---|---|
| 1 | "결제 정리" | 행동이 없음 | 무엇을 정리하는지 한 줄로 바꿀까요? |
| 2 | 두 파일에 같은 Task | 중복 | 하나를 보관할까요? |

### 확인 질문
- <필요할 때 1개만>
```

Rules for the text:

- Put the first action in the conclusion. The user must see it without scrolling.
- Write a date as `YYYY-MM-DD`. Add the day gap in parentheses.
- Do not write "오래 방치" without the day count. Use the number.
- Do not guess the reason for a stop. Write `이유 미상` and ask one question.
- Do not list a done task, unless it is in `done_but_asked`.
- Keep the total count equal to the number of files that are not `done`. State the count.
- Limit section 2 to 3 tasks. Put the rest in section 3 or 5 with a count.

## Step 5 — Close the loop

End with one of these lines. Use one line only.

- `1순위 하나만 지금 시작하세요. 나머지는 17:30에 다시 점검합니다.`
- `기한 지난 3건은 새 마감을 정하면 사라집니다. 지금 정할까요?`

Do not write a long encouragement. Do not ask more than one question.

## Step 6 — Follow-up actions

When the user gives a decision, run the change with `tasknotes-crud`:

- "미뤄" → change `due`. Add the reason to `Context`.
- "버려" → archive the file. Ask for confirmation once.
- "나눠" → keep the file. Add checklist parts. Create a second task only for a separate deliverable.
- "위임" → keep the file. Add `Context`: `- 2026-12-11: <이름>에게 위임`. Set `status: "done"` only after the user confirms the handover.

## Failure Handling

- If the folder is empty, answer: `Task 폴더가 비어 있습니다. 먼저 스캔해서 등록 후보를 만들까요?`
- If more than 60 tasks are open, group by project. Show the top 3 per project. Give the full count.
- If a file has a broken frontmatter, list it under `판단 필요` with the path. Do not fix it without the user's word.
- If `due` has a wrong format, treat it as `empty_due` and report the raw value.
