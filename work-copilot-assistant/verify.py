#!/usr/bin/env python3
"""회사 업무 비서 스킬 묶음 - 패키징 및 규격 검증.

실행: python3 verify.py
동작:
  1) dist/ 에 스킬별 개별 zip 6개를 만든다 (루트에 SKILL.md).
  2) agent-instructions.md / SKILL.md / zip / bundle 규격을 검사한다.
  3) 결과를 표로 출력하고 VALIDATION.md 에 기록한다.

외부 라이브러리 없이 표준 라이브러리만 사용한다.
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SKILLS = ROOT / "skills"

SKILL_NAMES = [
    "daily-teams-triage",
    "tasknotes-crud",
    "meeting-minutes-full",
    "backlog-nag-radar",
    "bilingual-ste-brief",
    "weekly-project-rollup",
]

MAX_INSTRUCTIONS = 8000
MAX_SKILL = 20000
ZIP_EPOCH = (2026, 12, 11, 0, 0, 0)

results: list[tuple[str, str, str, str]] = []  # (check, target, ok/warn/fail, detail)


def add(check: str, target: str, status: str, detail: str) -> None:
    results.append((check, target, status, detail))


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def frontmatter(text: str) -> dict[str, str]:
    """YAML frontmatter 에서 단순 스칼라 값만 읽는다."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    data: dict[str, str] = {}
    for line in block.splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith("#") or line.startswith((" ", "\t", "-")):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


# ---------------------------------------------------------------- build


def add_file(zf: zipfile.ZipFile, src: Path, arcname: str) -> None:
    info = zipfile.ZipInfo(arcname, date_time=ZIP_EPOCH)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, src.read_bytes())


def build_skill_zips() -> list[Path]:
    DIST.mkdir(exist_ok=True)
    made: list[Path] = []
    for name in SKILL_NAMES:
        src = SKILLS / name / "SKILL.md"
        out = DIST / f"{name}.zip"
        if out.exists():
            out.unlink()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            add_file(zf, src, "SKILL.md")  # 루트 바로 아래
        made.append(out)
    return made


def build_bundle() -> Path:
    out = DIST / "work-copilot-assistant-bundle.zip"
    if out.exists():
        out.unlink()
    files = [
        "README.md",
        "KO-GUIDE.md",
        "agent-instructions.md",
        "scheduled-prompts.md",
        "verify.py",
        "templates/tasknote-template.md",
    ]
    files += [f"skills/{n}/SKILL.md" for n in SKILL_NAMES]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in files:
            add_file(zf, ROOT / rel, rel)
        for name in SKILL_NAMES:
            add_file(zf, DIST / f"{name}.zip", f"dist/{name}.zip")
    return out


# ---------------------------------------------------------------- checks


def check_instructions() -> None:
    path = ROOT / "agent-instructions.md"
    if not path.exists():
        add("instructions", "agent-instructions.md", "fail", "파일 없음")
        return
    text = read_text(path)
    size = len(text)
    status = "ok" if size <= MAX_INSTRUCTIONS else "fail"
    add(
        "instructions 크기",
        "agent-instructions.md",
        status,
        f"{size:,}자 / 한도 {MAX_INSTRUCTIONS:,}자 (여유 {MAX_INSTRUCTIONS - size:,}자)",
    )
    for name in SKILL_NAMES:
        if name not in text:
            add("instructions 스킬 참조", name, "warn", "지침에 스킬 이름이 없음")
    if "Korean" not in text:
        add("instructions 한국어 규칙", "agent-instructions.md", "warn", "한국어 출력 규칙 문구 없음")
    if "Outlook" not in text:
        add("instructions 메일 제한", "agent-instructions.md", "warn", "메일 미연동 제한 문구 없음")


def check_skills() -> None:
    kebab = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
    for name in SKILL_NAMES:
        folder = SKILLS / name
        path = folder / "SKILL.md"
        if not path.exists():
            add("SKILL.md 존재", name, "fail", f"없음: {path}")
            continue
        text = read_text(path)
        fm = frontmatter(text)
        size = len(text)
        add(
            "SKILL.md 크기",
            name,
            "ok" if size < MAX_SKILL else "fail",
            f"{size:,}자 / 한도 {MAX_SKILL:,}자 미만",
        )
        fm_name = fm.get("name", "")
        add(
            "frontmatter name",
            name,
            "ok" if fm_name == name and kebab.match(fm_name) and 1 <= len(fm_name) <= 64 else "fail",
            f"name={fm_name!r} (폴더명 일치, kebab-case, 1~64자)",
        )
        desc = fm.get("description", "")
        desc_ok = 1 <= len(desc) <= 1024 and len(desc) > 0
        add(
            "frontmatter description",
            name,
            "ok" if desc_ok else "fail",
            f"{len(desc)}자 / 허용 1~1024자",
        )
        if not text.lstrip().startswith("---"):
            add("frontmatter 시작", name, "fail", "파일이 --- 로 시작하지 않음")
        # 한국어 출력 템플릿 유무
        add(
            "한국어 출력 템플릿",
            name,
            "ok" if "### 결론" in text else "warn",
            "`### 결론` 템플릿 포함" if "### 결론" in text else "결론 섹션 템플릿 없음",
        )


def list_zip(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as zf:
        return zf.namelist()


def check_zips() -> None:
    for name in SKILL_NAMES:
        path = DIST / f"{name}.zip"
        if not path.exists():
            add("개별 zip", f"{name}.zip", "fail", "파일 없음")
            continue
        names = list_zip(path)
        root_ok = names.count("SKILL.md") == 1
        wrapped = any(n.endswith("/SKILL.md") for n in names)
        status = "ok" if root_ok and not wrapped else "fail"
        detail = "루트: " + ", ".join(names)
        if wrapped:
            detail += " / 상위 폴더 래핑 발견"
        add("개별 zip 루트 SKILL.md", f"{name}.zip", status, detail)


def check_bundle() -> None:
    path = DIST / "work-copilot-assistant-bundle.zip"
    if not path.exists():
        add("통합 zip", "work-copilot-assistant-bundle.zip", "fail", "파일 없음")
        return
    names = list_zip(path)
    required = [
        "README.md",
        "KO-GUIDE.md",
        "agent-instructions.md",
        "scheduled-prompts.md",
        "templates/tasknote-template.md",
    ] + [f"skills/{n}/SKILL.md" for n in SKILL_NAMES] + [f"dist/{n}.zip" for n in SKILL_NAMES]
    missing = [r for r in required if r not in names]
    size = path.stat().st_size
    add(
        "통합 zip 내용",
        "work-copilot-assistant-bundle.zip",
        "ok" if not missing else "fail",
        f"{len(names)}개 항목, {size:,} bytes" + (f", 누락: {missing}" if missing else ", 필수 항목 모두 포함"),
    )


def check_docs() -> None:
    for rel in ["README.md", "KO-GUIDE.md", "scheduled-prompts.md", "templates/tasknote-template.md"]:
        path = ROOT / rel
        if not path.exists():
            add("문서 존재", rel, "fail", "파일 없음")
            continue
        size = len(read_text(path))
        add("문서 크기", rel, "ok" if size > 500 else "warn", f"{size:,}자")

    prompts = read_text(ROOT / "scheduled-prompts.md")
    for label, token in [("08:30", "08:30"), ("17:30", "17:30"), ("금 16:00", "16:00")]:
        add("예약 프롬프트", label, "ok" if token in prompts else "fail", f"'{token}' 포함 여부")

    template = read_text(ROOT / "templates/tasknote-template.md")
    fm = frontmatter(template)
    checks = {
        "tags": fm.get("tags", ""),
        "status": fm.get("status", ""),
        "priority": fm.get("priority", ""),
        "projects": fm.get("projects", ""),
        "contexts": fm.get("contexts", ""),
    }
    add("템플릿 tags", "tasknote-template.md", "ok" if "task" in checks["tags"] else "fail", checks["tags"])
    add(
        "템플릿 status/priority",
        "tasknote-template.md",
        "ok" if checks["status"] == "open" and checks["priority"] == "normal" else "fail",
        f"status={checks['status']}, priority={checks['priority']}",
    )
    add(
        "템플릿 projects 배열",
        "tasknote-template.md",
        "ok" if checks["projects"].startswith("[") and "[[" in checks["projects"] else "fail",
        checks["projects"],
    )
    for section in ["## Context", "## Source", "## Checklist"]:
        add("템플릿 본문 섹션", section, "ok" if section in template else "fail", section)

    readme = read_text(ROOT / "README.md")
    for name in SKILL_NAMES:
        add("README 스킬 안내", name, "ok" if name in readme else "fail", name)
    for token in ["Agent Builder", "Cowork", "Scheduled", "OneDrive", "TaskNotes"]:
        add("README 필수 안내", token, "ok" if token in readme else "warn", token)


def check_sentence_length() -> None:
    """영문 본문 문장 중 20단어를 넘는 것을 센다. 코드 블록과 한글 줄은 제외."""
    long_lines = []
    checked = 0
    for rel in ["agent-instructions.md"] + [f"skills/{n}/SKILL.md" for n in SKILL_NAMES]:
        text = read_text(ROOT / rel)
        in_code = False
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                continue
            if in_code or not stripped or stripped.startswith(("#", "<!--")):
                continue
            # 목록 기호·표 구분선·번호 제거
            stripped = re.sub(r"^(?:[-*>+]|\d+\.)\s+", "", stripped)
            if set(stripped) <= {"-", "|", ":", " "}:
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")] if "|" in stripped else [stripped]
            for cell in cells:
                # 한글/한자 포함 셀은 제외 (한국어 문장은 별도 규칙)
                if not cell or re.search(r"[\uac00-\ud7a3]", cell):
                    continue
                if cell.startswith(("`", "name:", "description:", "tags:", "title:")):
                    continue
                for sentence in re.split(r"(?<=[.!?])\s+", cell):
                    words = sentence.split()
                    if len(words) < 2:
                        continue
                    checked += 1
                    if len(words) > 20:
                        long_lines.append((rel, len(words), sentence[:100]))
    if long_lines:
        add("영문 문장 20단어 초과", "전체", "warn", f"{len(long_lines)}건 / 검사 {checked}문장")
        for rel, count, sample in long_lines[:15]:
            add("↳ 긴 문장", rel, "warn", f"{count}단어: {sample}")
    else:
        add("영문 문장 길이", "전체", "ok", f"20단어 초과 없음 (검사 {checked}문장)")


# ---------------------------------------------------------------- report


def build_validation_md() -> str:
    ok = sum(1 for r in results if r[2] == "ok")
    warn = sum(1 for r in results if r[2] == "warn")
    fail = sum(1 for r in results if r[2] == "fail")
    icon = {"ok": "✅", "warn": "⚠️", "fail": "❌"}

    lines = [
        "# 검증 결과 (VALIDATION)",
        "",
        f"- 실행: `python3 verify.py` (마지막 실행 {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')})",
        f"- 결과: 통과 {ok} · 경고 {warn} · 실패 {fail}",
        "",
        "## Zip 내용 (루트 확인)",
        "",
    ]
    for name in SKILL_NAMES:
        path = DIST / f"{name}.zip"
        if path.exists():
            with zipfile.ZipFile(path) as zf:
                info = zf.getinfo("SKILL.md")
                lines.append(f"- `dist/{name}.zip` → `SKILL.md` ({info.file_size:,} bytes, 루트 바로 아래)")
    bundle = DIST / "work-copilot-assistant-bundle.zip"
    if bundle.exists():
        lines.append(f"- `dist/work-copilot-assistant-bundle.zip` → {bundle.stat().st_size:,} bytes")
    lines += ["", "## 항목별 결과", "", "| | 검사 | 대상 | 내용 |", "|---|---|---|---|"]
    for check, target, status, detail in results:
        detail = detail.replace("|", "\\|")
        lines.append(f"| {icon[status]} | {check} | `{target}` | {detail} |")

    lines += [
        "",
        "## 규격 요약",
        "",
        "| 항목 | 한도 | 실제 |",
        "|---|---|---|",
        f"| `agent-instructions.md` | 8,000자 (공백 포함) | {len(read_text(ROOT / 'agent-instructions.md')):,}자 |",
    ]
    for name in SKILL_NAMES:
        lines.append(
            f"| `skills/{name}/SKILL.md` | 20,000자 미만 | {len(read_text(SKILLS / name / 'SKILL.md')):,}자 |"
        )
    lines += [
        "",
        "## 검증하지 못한 것",
        "",
        "- 실제 회사 테넌트의 Agent Builder / Copilot Cowork 업로드 성공 여부는 이 환경에서 확인할 수 없습니다.",
        "- 스킬 6개가 실제 Teams 지식 소스와 함께 동작하는지는 사내 계정에서만 확인됩니다.",
        "- `unzip` 명령이 없는 환경이라 zip 검증은 파이썬 `zipfile`로 수행했습니다(결과는 동일한 항목 목록).",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    if not SKILLS.is_dir():
        print("skills/ 폴더가 없습니다.", file=sys.stderr)
        return 2

    build_skill_zips()
    check_instructions()
    check_skills()
    check_zips()
    check_docs()
    check_sentence_length()
    build_bundle()
    check_bundle()

    report = build_validation_md()
    (ROOT / "VALIDATION.md").write_text(report, encoding="utf-8")

    for check, target, status, detail in results:
        icon = {"ok": "OK  ", "warn": "WARN", "fail": "FAIL"}[status]
        print(f"[{icon}] {check:24s} {target:36s} {detail}")

    fails = [r for r in results if r[2] == "fail"]
    print()
    print(f"총 {len(results)}건 · 실패 {len(fails)}건 · 결과 파일: VALIDATION.md")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
