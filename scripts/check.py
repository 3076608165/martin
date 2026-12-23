"""Check Martin's Markdown catalog offline. No model or third-party packages."""

from collections import Counter
from pathlib import Path
import re
import sys
import unicodedata

REFS = Path(__file__).resolve().parents[1] / "skills/martin/references"
ROW = re.compile(r"\| \[([^|\]]+)\]\(roles/([a-z0-9-]+)\.md\) \| ([^|]+) \| ([^|]+) \| (deep|lite) \|")


def check(refs=REFS):
    errors, seen, ids, tiers = [], {}, Counter(), Counter()
    for n, line in enumerate((refs / "roles.md").read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|") or line.startswith(("| ---", "| 职业 |")):
            continue
        row = ROW.fullmatch(line.rstrip())
        if not row:
            errors.append(f"roles.md:{n} 格式错误")
            continue
        name, rid, aliases, task, level = row.groups()
        ids[rid] += 1
        tiers[level] += 1
        if not task.strip():
            errors.append(f"{rid} 缺少任务")
        for label in [name, rid, *aliases.split("、")]:
            key = " ".join(unicodedata.normalize("NFKC", label).casefold().split())
            if not key or key in seen:
                errors.append(f"roles.md:{n} 名称或别名冲突 {label!r} ({seen.get(key, '-')}, {rid})")
            seen[key] = rid
    files = {p.stem for p in (refs / "roles").glob("*.md") if p.is_file()}
    errors.extend(f"重复行 {i}" for i, count in ids.items() if count > 1)
    errors.extend(f"缺文件 {i}" for i in sorted(ids.keys() - files))
    errors.extend(f"未索引 {i}" for i in sorted(files - ids.keys()))
    if len(ids) != 100 or tiers != {"deep": 15, "lite": 85}:
        errors.append(f"预期 100 个职业，实际 {len(ids)} 个，分层为 {dict(tiers)}")
    return errors


if __name__ == "__main__":
    issues = check()
    print("\n".join(issues) or "OK: 100 roles (15 deep, 85 lite)")
    sys.exit(bool(issues))
