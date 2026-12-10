---
name: weekly-project-rollup
description: Report one week of task status by project, with done, in-progress, carried-over, new, and blocked counts, the week's decisions, and next week's first three actions. Use when the user says "주간 정리", "이번 주 뭐 했지", "프로젝트별로 정리", "금요일 리캡", "주간 보고", "다음 주 계획", "weekly recap", "project status this week", or asks for a Friday summary before the week ends. Also use when a manager needs a short weekly status line per project. Do not use for one day, and do not use to write minutes.
---

# Weekly Project Rollup

## Purpose

This skill makes one page that shows the week by project. The page answers: what closed, what moved, what is at risk, and what starts on Monday.

The user loses track of projects. The count and the carry-over list are the value. A story is not the value.

## Inputs

- Task folder: `Tasks/`. Read every project folder.
- Week window. Default: Monday 00:00 to Sunday 23:59 of the current week. If the user says "지난 7일", use the last 7 days and say so.
- Optional: meeting minutes files for the week. Use them for the decision list.
- Optional: triage reports for the week. Use them for new items that never became a task.
- Today's date.

## Step 1 — Read the tasks

1. List each project folder under `Tasks/`.
2. Read the frontmatter of each file.
3. Read the body of a file only when you need the completion line or the decision.
4. Build one row for each file: project, title, status, priority, due, created date, last change date, completion date.
5. Get the created date from `dateCreated` if it exists. Otherwise use the file name date.
6. Get the completion date from `completedDate` if it exists. Otherwise use the last `Context` line with `완료`.

## Step 2 — Classify each task

| Class | Rule |
|---|---|
| `완료` | `status: done`, and the completion date is inside the week |
| `진행` | `status: in-progress`, or `open` with a change inside the week |
| `신규` | created inside the week, not `done` |
| `이월` | created before the week, still not `done` |
| `지연` | not `done`, and `due` < today |
| `위험` | `지연` with `priority: high`, or another person waits on it |
| `정체` | no change for 14 days, not `done` |

A task can be in more than one class. Show the primary class in the table. Show `지연` and `위험` as separate counts.

## Step 3 — Check the arithmetic

1. For each project: `완료 + 진행 + 신규 + 이월` must be equal to the number of open or changed files in that project.
2. Add the project totals. The sum must be equal to the total file count.
3. If a number does not match, fix the rows. Do not send a total that you did not check.

## Step 4 — Find the week's decisions

1. Read the `Context` lines added in the week.
2. Read the minutes files for the week.
3. Take a line as a decision only when it holds a choice and a result. Example: "재시도 3회로 확정".
4. Do not take a status line as a decision. Example: "진행 중" is not a decision.
5. Give the source for each decision.

## Step 5 — Write the rollup (Korean)

```markdown
### 결론
- 이번 주 (2026-12-08 ~ 12-12): 완료 N건 · 이월 M건 · 신규 K건 · 위험 R건
- 위험 프로젝트: <이름> (<사유 한 줄>)
- 다음 주 1순위: <프로젝트> — <행동>

### 1. 프로젝트 요약
| 프로젝트 | 완료 | 진행 | 신규 | 이월 | 지연 | 위험 |
|---|---|---|---|---|---|---|
| [[결제개편]] | 3 | 2 | 1 | 2 | 1 | 1 |
| [[검증자동화]] | 1 | 3 | 0 | 4 | 0 | 0 |
| **합계** | **4** | **5** | **1** | **6** | **1** | **1** |

### 2. 프로젝트별 상세

#### [[결제개편]] — 위험 1
- 완료: 재시도 정책 확인 (12-10), 결제 실패 로그 정리 (12-11), API 문서 갱신 (12-12)
- 이월: 재시도 백오프 구현 (12-09 → 다음 주), 실패 알림 추가 (12-08 → 다음 주)
- 위험: "재시도 백오프 구현" — 마감 12-11 지남, 김팀장 대기
- 이번 주 결정: 재시도 횟수 3회, 백오프 1초·2초·4초 (출처: 12-10 정기회의)
- 다음 주 1순위: 백오프 구현 1시간, 김팀장 확인 후 배포

#### [[검증자동화]] — 위험 0
- 완료: ...
- 이월: ...
- 정체: "테스트 케이스 표 검토" — 14일 변경 없음
- 다음 주 1순위: ...

### 3. 이번 주 결정사항
| # | 결정 | 프로젝트 | 출처 | 영향 |
|---|---|---|---|---|
| 1 | 재시도 3회 고정 | [[결제개편]] | 12-10 회의 00:09:12 | API 전체 |

### 4. 위험·정체
| # | 항목 | 프로젝트 | 사유 | 필요한 결정 |
|---|---|---|---|---|
| 1 | 재시도 백오프 구현 | [[결제개편]] | 마감 2일 지남, 타인 대기 | 오늘 착수 또는 마감 재설정 |

### 5. 다음 주 계획 (프로젝트별 3건)
| 프로젝트 | 1 | 2 | 3 |
|---|---|---|---|
| [[결제개편]] | 백오프 구현 | 배포 체크리스트 | 알림 추가 |

### 6. 활동 없는 프로젝트
| 프로젝트 | 마지막 변경 | 제안 |
|---|---|---|
| [[검색개선]] | 2026-11-27 | 보관 또는 재개 결정 |
```

Rules for the report:

- Put the counts in the conclusion. Do not make the reader add numbers.
- Write the project name exactly as the folder name.
- Keep the task titles in the file title. Do not shorten a title in a way that changes the meaning.
- Give a date for every completed item. Use `MM-DD` in a list and `YYYY-MM-DD` in a table.
- Write `이월` only for a task that existed before the week. A new task is not a carry-over.
- Do not hide a delay. A delayed task appears in section 1, section 2, and section 4.
- Do not write a project that has no file. Use section 6 for a silent project.

## Step 6 — Offer the message draft

Write the draft only. Do not send it.

```markdown
### 팀 공유용 3줄 (초안)
- 이번 주 결제개편: 완료 3, 이월 2. 백오프 구현이 하루 늦습니다.
- 다음 주 화요일 배포를 목표로 합니다.
- 검증자동화는 테스트 표 검토가 2주 멈춰 있어 담당 확인이 필요합니다.
```

Rules:

- Keep the draft at 3 to 5 lines.
- Put one fact in one line.
- Add the ask in the last line.
- Mark a name only when the source holds the name.

## Step 7 — Close

End with one line and at most one question:

- `이월 6건 중 3건은 마감만 정하면 사라집니다. 지금 정할까요?`
- `다음 주 계획 3건을 Task로 등록할까요?`

## Failure Handling

- If the task folder has no change in the week, answer: `이번 주 변경이 없습니다. 스캔만 돌릴까요?`
- If the user asks for a month, use the same steps with a month window. Say the window in the conclusion.
- If two projects share one task, use the `projects` list. Count the task in each project and mark it `(공유)`.
- If a `Context` line has no date, do not use it as a week event. List it under `판단 필요`.
