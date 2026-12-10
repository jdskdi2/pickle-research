# 검증 결과 (VALIDATION)

- 실행: `python3 verify.py` (마지막 실행 2026-12-11 00:50)
- 결과: 통과 57 · 경고 0 · 실패 0

## Zip 내용 (루트 확인)

- `dist/daily-teams-triage.zip` → `SKILL.md` (10,193 bytes, 루트 바로 아래)
- `dist/tasknotes-crud.zip` → `SKILL.md` (10,562 bytes, 루트 바로 아래)
- `dist/meeting-minutes-full.zip` → `SKILL.md` (8,340 bytes, 루트 바로 아래)
- `dist/backlog-nag-radar.zip` → `SKILL.md` (7,000 bytes, 루트 바로 아래)
- `dist/bilingual-ste-brief.zip` → `SKILL.md` (7,543 bytes, 루트 바로 아래)
- `dist/weekly-project-rollup.zip` → `SKILL.md` (6,877 bytes, 루트 바로 아래)
- `dist/work-copilot-assistant-bundle.zip` → 76,194 bytes

## 항목별 결과

| | 검사 | 대상 | 내용 |
|---|---|---|---|
| ✅ | instructions 크기 | `agent-instructions.md` | 6,181자 / 한도 8,000자 (여유 1,819자) |
| ✅ | SKILL.md 크기 | `daily-teams-triage` | 8,965자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `daily-teams-triage` | name='daily-teams-triage' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `daily-teams-triage` | 548자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `daily-teams-triage` | `### 결론` 템플릿 포함 |
| ✅ | SKILL.md 크기 | `tasknotes-crud` | 9,453자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `tasknotes-crud` | name='tasknotes-crud' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `tasknotes-crud` | 522자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `tasknotes-crud` | `### 결론` 템플릿 포함 |
| ✅ | SKILL.md 크기 | `meeting-minutes-full` | 7,162자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `meeting-minutes-full` | name='meeting-minutes-full' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `meeting-minutes-full` | 574자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `meeting-minutes-full` | `### 결론` 템플릿 포함 |
| ✅ | SKILL.md 크기 | `backlog-nag-radar` | 6,058자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `backlog-nag-radar` | name='backlog-nag-radar' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `backlog-nag-radar` | 465자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `backlog-nag-radar` | `### 결론` 템플릿 포함 |
| ✅ | SKILL.md 크기 | `bilingual-ste-brief` | 6,704자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `bilingual-ste-brief` | name='bilingual-ste-brief' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `bilingual-ste-brief` | 538자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `bilingual-ste-brief` | `### 결론` 템플릿 포함 |
| ✅ | SKILL.md 크기 | `weekly-project-rollup` | 5,687자 / 한도 20,000자 미만 |
| ✅ | frontmatter name | `weekly-project-rollup` | name='weekly-project-rollup' (폴더명 일치, kebab-case, 1~64자) |
| ✅ | frontmatter description | `weekly-project-rollup` | 474자 / 허용 1~1024자 |
| ✅ | 한국어 출력 템플릿 | `weekly-project-rollup` | `### 결론` 템플릿 포함 |
| ✅ | 개별 zip 루트 SKILL.md | `daily-teams-triage.zip` | 루트: SKILL.md |
| ✅ | 개별 zip 루트 SKILL.md | `tasknotes-crud.zip` | 루트: SKILL.md |
| ✅ | 개별 zip 루트 SKILL.md | `meeting-minutes-full.zip` | 루트: SKILL.md |
| ✅ | 개별 zip 루트 SKILL.md | `backlog-nag-radar.zip` | 루트: SKILL.md |
| ✅ | 개별 zip 루트 SKILL.md | `bilingual-ste-brief.zip` | 루트: SKILL.md |
| ✅ | 개별 zip 루트 SKILL.md | `weekly-project-rollup.zip` | 루트: SKILL.md |
| ✅ | 문서 크기 | `README.md` | 7,854자 |
| ✅ | 문서 크기 | `KO-GUIDE.md` | 10,381자 |
| ✅ | 문서 크기 | `scheduled-prompts.md` | 4,897자 |
| ✅ | 문서 크기 | `templates/tasknote-template.md` | 2,249자 |
| ✅ | 예약 프롬프트 | `08:30` | '08:30' 포함 여부 |
| ✅ | 예약 프롬프트 | `17:30` | '17:30' 포함 여부 |
| ✅ | 예약 프롬프트 | `금 16:00` | '16:00' 포함 여부 |
| ✅ | 템플릿 tags | `tasknote-template.md` | [task] |
| ✅ | 템플릿 status/priority | `tasknote-template.md` | status=open, priority=normal |
| ✅ | 템플릿 projects 배열 | `tasknote-template.md` | ["[[{{프로젝트명}}]]"] |
| ✅ | 템플릿 본문 섹션 | `## Context` | ## Context |
| ✅ | 템플릿 본문 섹션 | `## Source` | ## Source |
| ✅ | 템플릿 본문 섹션 | `## Checklist` | ## Checklist |
| ✅ | README 스킬 안내 | `daily-teams-triage` | daily-teams-triage |
| ✅ | README 스킬 안내 | `tasknotes-crud` | tasknotes-crud |
| ✅ | README 스킬 안내 | `meeting-minutes-full` | meeting-minutes-full |
| ✅ | README 스킬 안내 | `backlog-nag-radar` | backlog-nag-radar |
| ✅ | README 스킬 안내 | `bilingual-ste-brief` | bilingual-ste-brief |
| ✅ | README 스킬 안내 | `weekly-project-rollup` | weekly-project-rollup |
| ✅ | README 필수 안내 | `Agent Builder` | Agent Builder |
| ✅ | README 필수 안내 | `Cowork` | Cowork |
| ✅ | README 필수 안내 | `Scheduled` | Scheduled |
| ✅ | README 필수 안내 | `OneDrive` | OneDrive |
| ✅ | README 필수 안내 | `TaskNotes` | TaskNotes |
| ✅ | 영문 문장 길이 | `전체` | 20단어 초과 없음 (검사 585문장) |
| ✅ | 통합 zip 내용 | `work-copilot-assistant-bundle.zip` | 18개 항목, 76,194 bytes, 필수 항목 모두 포함 |

## 규격 요약

| 항목 | 한도 | 실제 |
|---|---|---|
| `agent-instructions.md` | 8,000자 (공백 포함) | 6,181자 |
| `skills/daily-teams-triage/SKILL.md` | 20,000자 미만 | 8,965자 |
| `skills/tasknotes-crud/SKILL.md` | 20,000자 미만 | 9,453자 |
| `skills/meeting-minutes-full/SKILL.md` | 20,000자 미만 | 7,162자 |
| `skills/backlog-nag-radar/SKILL.md` | 20,000자 미만 | 6,058자 |
| `skills/bilingual-ste-brief/SKILL.md` | 20,000자 미만 | 6,704자 |
| `skills/weekly-project-rollup/SKILL.md` | 20,000자 미만 | 5,687자 |

## 검증하지 못한 것

- 실제 회사 테넌트의 Agent Builder / Copilot Cowork 업로드 성공 여부는 이 환경에서 확인할 수 없습니다.
- 스킬 6개가 실제 Teams 지식 소스와 함께 동작하는지는 사내 계정에서만 확인됩니다.
- `unzip` 명령이 없는 환경이라 zip 검증은 파이썬 `zipfile`로 수행했습니다(결과는 동일한 항목 목록).
