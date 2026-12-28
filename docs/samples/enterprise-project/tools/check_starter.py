"""Offline checks for this training kit. No network, application or Copilot calls."""

from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
GITHUB = ROOT / ".github"


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


def read(path):
    return path.read_text(encoding="utf-8")


def load(relative):
    return yaml.safe_load(read(ROOT / relative))


def dependency_status(evidence):
    """Classify a confirmed finding from a synthetic snapshot only."""
    require(evidence.get("fixture") is True, "Only training fixtures are supported")
    version = evidence.get("publishedFix")
    if version is None:
        return "AWAITING_VENDOR_FIX" if evidence.get("vendorConfirmedNoFix") is True else "AVAILABILITY_UNVERIFIED"
    registry = load("governance/repositories.yml")["registries"].get(evidence.get("ecosystem"))
    if not registry or registry["id"] != evidence.get("source"):
        return "AVAILABILITY_UNVERIFIED"
    versions = evidence.get("availableVersions")
    if evidence.get("inventory") != "authoritative-for-exercise" or not isinstance(versions, list):
        return "AVAILABILITY_UNVERIFIED"
    if version not in versions:
        return "BLOCKED_REPOSITORY"
    if evidence.get("approved") is not True:
        return "BLOCKED_APPROVAL"
    if evidence.get("compatible") is not True:
        return "BLOCKED_COMPATIBILITY"
    return "READY_FOR_REMEDIATION"


def check_profile(name, overrides=None):
    """Verify only the flat migration keys in the supplied example YAML files."""
    expected = {"dev": ("simulated", "capture"), "test": ("sandbox", "allowlist"),
                "prod": ("live", "authorized")}
    require(name in expected, "Missing or invalid environment")
    base = load("environments/profiles/application.yml")["migration"]
    require(base == {"enabled": False, "mode": "disabled", "notifications": "disabled"},
            "Unsafe base defaults")
    profile = load(f"environments/profiles/application-{name}.yml")["migration"]
    effective = {**base, **profile, **(overrides or {})}
    mode, notify = expected[name]
    require(effective == {"enabled": True, "mode": mode, "notifications": notify},
            f"Unexpected configuration for {name}")


def header(path):
    parts = read(path).split("---\n", 2)
    require(len(parts) == 3 and not parts[0] and parts[2].strip(), path)
    return yaml.safe_load(parts[1])


def check():
    for path in ROOT.rglob("*.yml"):
        require(isinstance(yaml.safe_load(read(path)), dict), path)
    agents = list((GITHUB / "agents").glob("*.agent.md"))
    skills = list((GITHUB / "skills").glob("*/SKILL.md"))
    instructions = list((GITHUB / "instructions").glob("*.instructions.md"))
    require((len(agents), len(skills), len(instructions)) == (13, 27, 6), "Unexpected catalog size")
    catalog = read(ROOT / "CATALOG.md")
    linked = set()
    for path in agents + skills:
        data = header(path)
        name = path.parent.name if path in skills else path.name.removesuffix(".agent.md")
        require(data["name"] == name and data["description"].strip(), path)
        require(path.relative_to(ROOT).as_posix() in catalog, f"Missing catalog entry for {name}")
        if path in agents:
            require(data["target"] == "github-copilot", path)
            tools = set(data["tools"])
            require(tools <= {"read", "search", "edit", "execute", "agent"}, path)
            require(("agent" in tools) == (name == "orchestrator"), path)
            if name in {"analyst", "architect", "compliance", "discovery", "security-engineer", "code-reviewer"}:
                require(tools == {"read", "search"}, f"Unexpected access for {name}")
            linked.update(re.findall(r"\.\./skills/([a-z0-9-]+)/SKILL\.md", read(path)))
    require(linked == {p.parent.name for p in skills}, "Unbound or missing skill")
    for path in instructions:
        require(header(path)["applyTo"].strip(), path)
    docs = list(ROOT.rglob("*.md"))
    for path in docs:
        for ref in re.findall(r"\]\(([^)]+)\)", read(path)):
            if ref.startswith(("https://", "#")):
                continue
            target = (path.parent / ref.split("#")[0]).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), f"{path} -> {ref}")
    registry = load("governance/repositories.yml")
    for flag in ("publicFallback", "manualArtifactInstallation", "allowForcedUpgrades", "allowMirrorOverrides"):
        require(registry.get(flag) is False, flag)
    for name in ("dev", "test", "prod"):
        check_profile(name)
    evidence = load("specs/changes/SEC-001/evidence.yml")
    require(dependency_status(evidence) == "BLOCKED_REPOSITORY", "Unexpected SEC-001 outcome")
    print(f"OK: {len(agents)} agents, {len(skills)} skills, {len(instructions)} instructions, "
          f"{len(docs)} Markdown files, three profiles and SEC-001")


if __name__ == "__main__":
    check()
