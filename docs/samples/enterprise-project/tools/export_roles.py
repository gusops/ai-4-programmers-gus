"""Bundle selected reusable Copilot roles and their directly linked procedures."""

import argparse
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".github" / "agents"
SKILLS = ROOT / ".github" / "skills"


def bundle(output, roles):
    known = {p.name.removesuffix(".agent.md"): p for p in AGENTS.glob("*.agent.md")}
    selected = set(roles) or set(known)
    if not selected or selected - known.keys():
        raise ValueError(f"Unknown or missing roles: {sorted(selected - known.keys())}")
    paths = set()
    for role in selected:
        agent = known[role]
        paths.add(agent)
        names = re.findall(r"\]\(\.\./skills/([a-z0-9-]+)/SKILL\.md\)", agent.read_text(encoding="utf-8"))
        if not names:
            raise ValueError(f"No linked procedures for {role}")
        paths.update(SKILLS / name / "SKILL.md" for name in names)
    for path in paths:
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f"Missing or redirected source: {path}")
    if output.suffix.lower() != ".zip":
        raise ValueError("Supply a new .zip file")
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for path in sorted(paths):
            archive.write(path, path.relative_to(ROOT).as_posix())
    return len(paths)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("roles", nargs="*")
    args = parser.parse_args()
    try:
        count = bundle(args.output, args.roles)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Bundled {count} files in {args.output}")
