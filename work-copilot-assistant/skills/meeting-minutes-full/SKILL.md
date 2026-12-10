---
name: meeting-minutes-full
description: Turn a meeting transcript into complete structured minutes in Korean, with every agenda item, each decision, each quote, and the user's own action items. Use when the user pastes a transcript, points to a Teams meeting transcript or recap file, or says "회의록 써줘", "회의 내용 정리", "녹취록 정리", "회의 전문으로 정리해줘", "액션아이템 뽑아줘", "write the minutes", "summarize this transcript", or "extract action items from this meeting". Use when completeness matters more than brevity. Do not use for a single message thread, and do not invent a speaker or a decision that the transcript does not hold.
---

# Meeting Minutes — Full Coverage

## Purpose

This skill writes minutes from a meeting transcript. The minutes must hold every agenda item and every decision. The minutes must also hold the user's action items. A short summary is not enough for this skill.

Two failure modes are forbidden:

1. An agenda item disappears because it had no decision.
2. A task for the user becomes a line of prose and no task file.

## Inputs

Get these values. Ask only for a missing value that changes the output:

- Transcript text, or the path of the transcript file.
- Meeting name, date, time, and attendees. If the transcript does not show them, write `확인 불가`.
- The user's name in the meeting. Default: the user's display name.
- Optional: the agenda document. Use it to check coverage.

If the transcript is shorter than 300 characters, tell the user: `전문이 너무 짧습니다. 빠진 부분이 있으면 붙여 주세요.` Then continue with what you have.

## Step 1 — Read the full transcript

1. Read the transcript from the first line to the last line. Do not stop at the first summary.
2. Note the time marks. Use the format in the source: `00:12:34` or `12:34`.
3. Build a speaker list. Use the names as written.
4. If a speaker has no name, write `화자 1`, `화자 2`, and keep the same label for the same voice.
5. If the text is garbled or empty in a range, record the range. Example: `00:18:10~00:18:40 음성 불명`.
6. If the transcript is long, read it in parts. Count the parts. Do not skip a part.

## Step 2 — Build the topic list

1. Split the transcript into topics. A topic starts when the subject changes.
2. Give each topic a short title.
3. Write the time range of each topic.
4. Count the topics. Write the count. You will check the minutes against this count.
5. If the agenda document exists, map each agenda line to a topic. Add a topic for each agenda line that has no match, and write `다뤄지지 않음`.

## Step 3 — Extract for each topic

For each topic, capture these items:

- `결론`: the result in one sentence. If there is no result, write `결론 없음`.
- `결정`: each decision, with the exact wording and the decider.
- `근거`: the sentence or the number that supports the decision. Use a timestamp.
- `이견`: a stated disagreement, with the speaker.
- `보류`: an item that moved to a later meeting or to another person.
- `수치`: numbers, dates, versions, counts, and limits, copied exactly.
- `약속`: a promise, with the speaker and the target time.

Do not improve the wording of a decision. Keep the speaker's words.

## Step 4 — Extract action items

Take an action item when one condition is true:

- A person accepts work: `제가 하겠습니다`, `제가 확인할게요`, `I'll take it`, `I will check`.
- The chair assigns work: `종두님 이거 부탁드려요`, `@jongdu please`.
- A person gives a date for a deliverable.
- A follow-up is needed to close a decision.
- A review or an approval is named.

For each action item, record:

- Owner. Use the exact name. If the owner is unclear, write `담당 미정`.
- Action. One physical step.
- Due. Use the stated date. If no date is stated, write `미정`. Do not guess.
- Evidence. Timestamp and the quoted sentence.
- Type: `내 일` or `타인`.

Set `내 일` when the owner is the user, or the owner is `담당 미정` and the work falls in the user's area.

## Step 5 — Check coverage

Before you write the minutes, run this check:

1. Topic count in the transcript equals topic count in the minutes.
2. Every decision has a decider and a timestamp.
3. Every number in the transcript appears in the minutes, or the minutes say why it is left out.
4. Every `약속` has an owner.
5. Every `보류` item has a next check point.
6. Every inaudible range appears in section 8.

If a check fails, fix the minutes before you send them. Do not send a warning about the gap instead of the fix.

## Step 6 — Write the minutes (Korean)

Use this template. Keep the section numbers.

```markdown
### 결론
1. <가장 중요한 결과 한 문장>
2. <두 번째 결과: 일정·범위·비용 중 바뀐 것>
3. <내가 해야 할 일의 수와 첫 행동>

- 회의: <회의명> · <YYYY-MM-DD HH:MM> · <길이>
- 참석: <이름>, <이름> (총 N명)
- 안건 수: N개 (다뤄짐 M개 / 다뤄지지 않음 K개)
- 액션아이템: 총 N건 (내 일 M건)

### 1. 안건별 정리

#### 1-1. <안건 제목> (00:03:10~00:11:45)
- **결론**: <한 문장> / 결론 없음
- **결정**: <결정 내용> — 결정자: <이름>
- **근거**: "00:09:12 <원문 인용>"
- **이견**: <이름>: "<원문>" (없으면 생략)
- **보류**: <내용> → <다음 확인 시점>
- **수치**: <숫자·날짜·버전 원문>

### 2. 결정사항
| # | 결정 | 결정자 | 근거(타임스탬프) | 영향 범위 |
|---|---|---|---|---|
| 1 | 재시도 횟수를 3회로 고정 | 김팀장 | 00:09:12 | 결제 API 전체 |

### 3. 내 할 일
| # | 할 일 | 기한 | 근거(타임스탬프) | 우선순위 | 프로젝트 | 다음 행동 |
|---|---|---|---|---|---|---|
| 1 | 재시도 정책 문서 갱신 | 2026-12-15 | 00:12:40 "종두님이 문서 정리해 주세요" | high | [[결제개편]] | 30분 안에 문서 초안 |

### 4. 다른 사람 할 일
| 담당 | 할 일 | 기한 | 근거(타임스탬프) |
|---|---|---|---|

### 5. 미결·보류
| 안건 | 상태 | 다음 확인 | 담당 |
|---|---|---|---|
| 재시도 백오프 방식 | 보류 | 2026-12-18 정기회의 | 김팀장 |

### 6. 숫자·약속 (원문)
| 항목 | 값 | 발언자 | 타임스탬프 |
|---|---|---|---|
| 재시도 횟수 | 3회 | 김팀장 | 00:09:12 |
| 배포일 | 12월 18일 | 이과장 | 00:21:05 |

### 7. 다음 회의
- 일시: / 안건: / 준비물:

### 8. 확인 불가 구간
| 구간 | 사유 | 확인 방법 |
|---|---|---|
| 00:18:10~00:18:40 | 음성 불명 | 녹음 재확인 |
```

Rules for the minutes:

- Put a fact in one place. Do not repeat the same decision in two sections.
- Keep the original numbers. Do not round them. Do not convert a unit.
- Write `확인 불가` when the transcript does not hold the value. Do not fill the gap with a likely value.
- Do not add a decision that no person stated.
- Do not write "논의함" without the result. Write `결론 없음` and the open point.
- Keep the section 1 order equal to the transcript order. This makes a check easy.

## Step 7 — Hand off the action items

1. Take the `내 일` rows.
2. Use `tasknotes-crud` to build one task block for each row.
3. Set `contexts: ["work", "meeting"]`.
4. Put the meeting name and the timestamp in `## Source`.
5. Put the quoted sentence in `## Context`.
6. Show the blocks under a heading: `### TaskNotes 등록 후보 (Cowork에서 실행)`.

## Step 8 — Offer the follow-up message

Offer one option, not a message that you send:

- `회의 요약을 Teams 채팅에 붙일 초안을 만들까요?`
- `내 할 일 3건을 Task로 등록할까요?`

End after one offer.

## Failure handling

- If the transcript holds no time marks, use the speaker order and write `타임스탬프 없음`.
- If the transcript mixes two languages, keep the original words. Write the minutes in Korean.
- If a speaker name is a machine label, keep the label and add `(이름 확인 필요)`.
- If the meeting has more than 20 topics, split section 1 into two parts. Keep the topic count line.
- If the user asks for a short version, give the conclusion and the action table first. Then add: `전문 기준 전체 정리는 별도로 보관했습니다.` Do not drop the full version without the user's agreement.
