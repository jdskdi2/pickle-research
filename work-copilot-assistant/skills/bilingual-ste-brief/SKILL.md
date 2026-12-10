---
name: bilingual-ste-brief
description: Write a conclusion-first Korean and English brief, a controlled-English translation, or a five-minute pre-meeting brief for mixed Korean and English meetings. Use when the user says "영어로 정리해줘", "한영으로 요약", "이 스레드 요약", "미팅 전에 5분 브리핑", "이 문장 영어로 다듬어줘", "번역해줘", "영어로 말할 문장 만들어줘", "summarize in English and Korean", "translate this", "make this sound natural in English", or when a thread mixes Korean and English and the user must answer in English. Do not use for meeting minutes with full agenda coverage; use meeting-minutes-full for that.
---

# Bilingual STE Brief

## Purpose

This skill makes a short, clear brief in Korean and English. It applies ASD-STE100 habits: one fact in one sentence, active voice, a condition before the command. It keeps every number and every name.

The user speaks Korean and works in English meetings. The output must be easy to say out loud.

## Modes

Select one mode from the request:

| Mode | Trigger | Output |
|---|---|---|
| A. Brief | "요약", "정리", "브리핑" | Conclusion first, Korean body, English key points |
| B. Translate | "번역", "영어로", "한국어로" | Source text and target text, same order |
| C. Meeting prep | "미팅 전", "5분 브리핑" | Background, numbers, questions, 5 sentences |
| D. Polish | "다듬어", "자연스럽게", "어색해" | Corrected text, change list, one sentence reason for each change |

If the request holds two modes, do mode C first for a meeting request. Otherwise do the first mode in the sentence. Ask one question only when the mode changes the output.

## Rules for English

1. Keep a sentence at 20 words or fewer.
2. Put one action or one fact in a sentence.
3. Use the active voice. Name the actor. Write "The team will test it", not "It will be tested".
4. Use simple present, simple past, or simple future. Do not use the perfect tense unless the time range matters.
5. Put a condition first, then a comma, then the command. Example: "If the build fails, stop the release."
6. Use `must` for a requirement. Use `can` for a possibility. Do not use `should` for a requirement.
7. Use one word for one meaning. Do not switch between "check" and "verify" in the same text.
8. Do not use an idiom, a joke, or a sports metaphor.
9. Do not use a contraction in a written brief. Use the full form.
10. Keep a technical term, a product name, an identifier, and a code path as they are.
11. Do not start a sentence with "Regarding" or "In terms of". Start with the subject.
12. Remove these words: "basically", "actually", "just", "quite", "very", "some".

## Rules for Korean

1. Put the conclusion in the first line.
2. Keep a sentence short. Put one fact in a sentence.
3. Use the active voice. Name the person or the team.
4. Do not use "~것 같습니다" for a fact. Write the fact, or write `확인 불가`.
5. Keep numbers, dates, and names exactly. Do not round a number.
6. Remove "말씀드리면", "우선", "일단", "혹시" when they carry no meaning.
7. Use a table for three or more items.
8. Do not add an opinion that the source does not hold.

## Mode A — Brief

1. Read the full text. Build the topic list.
2. Write one conclusion line. Use the result, not the process.
3. Write 3 to 7 Korean points. Put the most important point first.
4. Write the English key points. Keep the same order as the Korean points.
5. Copy each number, date, name, and version. Do not translate a version number.
6. List the user's action items.
7. List the open question that the user must answer.

```markdown
### 결론
<한 문장: 무엇이 정해졌고 무엇이 남았는지>

### 핵심 (KO)
1. <사실 1>
2. <사실 2>
3. <사실 3>

### Key points (EN)
1. <Fact 1>
2. <Fact 2>
3. <Fact 3>

### 숫자·일정
| 항목 | 값 | 출처 |
|---|---|---|
| 배포일 | 2026-12-18 | 김팀장 / 12-11 10:20 |

### 내 할 일
- <행동> — <기한>

### 답해야 할 질문
- <질문 한 줄> (없으면 "없음")

### 바로 쓸 영어 (3문장)
- "The release date is December 18. I will send the test result on December 15."
```

## Mode B — Translate

1. Translate in the same order. Do not merge two sentences into one.
2. Split a long source sentence into two target sentences. Keep every fact.
3. Keep the source text visible. Put the target text under each block.
4. Mark each place where the source is ambiguous: `[원문 모호: ...]`.
5. Do not add a fact that the source does not hold. Do not remove a hedge that changes the meaning. Example: "가능할 것 같습니다" → "We can possibly do it", not "We will do it".
6. After the translation, list the terms that you kept in English.

```markdown
### 원문 (KO)
<원문>

### English (STE style)
<번역>

### 용어 유지
| 원문 | 유지한 표기 | 이유 |
|---|---|---|
| 재시도 정책 | retry policy | 팀 문서의 표기와 일치 |

### 확인 필요
- <모호한 부분>
```

For English to Korean, swap the headings. Keep the English source under `### 원문 (EN)`.

## Mode C — Meeting prep

Use this before a meeting. Keep the total under one screen.

```markdown
### 결론
- 이번 미팅의 목적: <한 문장>
- 내가 가져갈 것: <자료·숫자·결정>

### 배경 (3줄)
1. <현재 상태>
2. <지난 회의 이후 바뀐 것>
3. <오늘 정해야 하는 것>

### 핵심 숫자
| 항목 | 값 |
|---|---|
| 오픈 이슈 | 4건 |

### 예상 질문과 답 (3개)
| 예상 질문 (EN) | 답 (EN, 2문장) | 근거 |
|---|---|---|
| "What is the rollback plan?" | "We can roll back in 5 minutes. The script is ready." | 12-10 회의 |

### 바로 쓸 영어 (5문장)
1. "I will start with the current status."
2. ...
```

Rules for mode C:

- Do not invent a question that the sources do not support. Mark a guessed question with `가정:`.
- Keep each English sentence sayable in one breath. Test with a 15-word limit for spoken lines.
- Give one answer per question. Do not give three options in a spoken line.

## Mode D — Polish

1. Keep the user's meaning and level of certainty.
2. Keep the user's name and the team name.
3. Remove the words in the English rules and the Korean rules.
4. Show the corrected text first.
5. Show a change table. Give one reason per change.

```markdown
### 수정본
<수정된 문장>

### 바뀐 점
| 원문 | 수정 | 이유 |
|---|---|---|
| "I think maybe we should..." | "We must decide by Friday." | 결정을 희미하게 만들지 않음 |

### 그대로 둔 것
- <표현> — <이유>
```

## Quality Check

1. The first line holds the conclusion.
2. Every number and name is equal to the source.
3. No English sentence is longer than 20 words.
4. No sentence holds two actions.
5. The Korean text holds no filler.
6. Each open question has an owner, or is marked `담당 미정`.
7. The brief fits one screen. If not, split it and keep the conclusion on top.

## Failure Handling

- If the source is too short to summarize, write the text back with a cleanup and say: `요약할 내용이 짧아 문장만 다듬었습니다.`
- If the source is a long thread, summarize by topic. Do not summarize message by message.
- If the user asks for a native tone that conflicts with STE, keep the facts and the structure. Tell the user: `표현은 자연스럽게 바꿨고, 문장 구조는 그대로 짧게 두었습니다.`
- If a term has two meanings in the company, keep both and mark them: `retry (재시도) / retry (재처리)`.
