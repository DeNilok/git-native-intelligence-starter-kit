#!/usr/bin/env python3
"""Read-only structural lint for synthetic Markdown knowledge workspaces.

Original educational helper: Dmytro Nedvetskyi, CC BY 4.0.
No third-party packages, network, model calls, writes or automatic commits.
"""
import argparse
import csv
import hashlib
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

SOURCE_ID = re.compile(r"E\d{3,}")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")
STATUSES = {"approved", "proposed", "observed", "policy", "withdrawn"}
REGISTRY_FIELDS = ["id", "path", "observed", "status", "effective", "sha256"]


def under(path, root):
    try:
        path.resolve().relative_to(root)
        return True
    except (ValueError, RuntimeError, OSError):
        return False


def is_date(value):
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and date.fromisoformat(value) is not None
    except (ValueError, TypeError):
        return False


def scan(root):
    root = root.resolve()
    errors, warnings, sources = [], [], {}
    required = ["AGENTS.md", "wiki/index.md", "state/current.md", "CHANGELOG.md"]
    for name in required:
        p = root / name
        if not under(p, root) or not p.is_file():
            errors.append(f"Missing/out-of-scope required file: {name}")
    raw = root / "raw"
    if not raw.is_dir() or not under(raw, root):
        errors.append("Missing/out-of-scope raw/ directory")
        return errors, warnings, 0
    for p in sorted(raw.glob("*.md")):
        sid = p.stem
        if not SOURCE_ID.fullmatch(sid):
            errors.append(f"Invalid source filename: {p.name}")
            continue
        if not under(p, root) or p.is_symlink() or not p.is_file():
            errors.append(f"Unsafe source path: raw/{p.name}")
            continue
        try:
            blob = p.read_bytes()
            lines = blob.decode("utf-8").splitlines()
        except (OSError, UnicodeError) as exc:
            errors.append(f"{p.name}: cannot read UTF-8: {exc}")
            continue
        if not lines or not re.match(r"^#\s+" + re.escape(sid) + r"\b", lines[0]):
            errors.append(f"{p.name}: title must start with source ID")
        # Parse only the header, never body text that may contain metadata-like strings.
        fields = {}
        for line in lines[1:]:
            if not line.strip():
                break
            key, sep, val = line.partition(":")
            if sep:
                k = key.strip().lower()
                if k in fields:
                    errors.append(f"{p.name}: duplicate metadata key {k}")
                fields[k] = val.strip()
        for key in ("observed", "source", "status", "effective"):
            if not fields.get(key):
                errors.append(f"{p.name}: missing {key}")
        status = fields.get("status", "")
        if status not in STATUSES:
            errors.append(f"{p.name}: invalid status {status!r}")
        if not is_date(fields.get("observed", "")):
            errors.append(f"{p.name}: invalid observed date")
        eff = fields.get("effective", "")
        if status in {"approved", "policy"}:
            if not is_date(eff):
                errors.append(f"{p.name}: approved/policy needs ISO effective date")
            if not fields.get("authority"):
                warnings.append(f"{p.name}: explicit Authority missing; verify owner")
        elif eff not in {"N/A", "not approved"} and not is_date(eff):
            errors.append(f"{p.name}: invalid effective field")
        sources[sid] = (p, fields, hashlib.sha256(blob).hexdigest())
    if not sources:
        errors.append("No valid raw Markdown sources")
    for sid, (_, fields, _) in sources.items():
        for prior in SOURCE_ID.findall(fields.get("supersedes", "")):
            if prior == sid or prior not in sources:
                errors.append(f"{sid}: invalid supersession target {prior}")

    registry = root / "registry.csv"
    if registry.exists() or registry.is_symlink():
        if not under(registry, root) or registry.is_symlink():
            errors.append("Unsafe registry.csv path")
        else:
            seen = set()
            try:
                with registry.open(encoding="utf-8", newline="") as handle:
                    reader = csv.DictReader(handle)
                    if reader.fieldnames != REGISTRY_FIELDS:
                        errors.append("registry.csv: expected columns " + ",".join(REGISTRY_FIELDS))
                    for row in reader:
                        sid = row.get("id", "")
                        if sid in seen:
                            errors.append(f"registry.csv: duplicate {sid}")
                        seen.add(sid)
                        if sid not in sources:
                            errors.append(f"registry.csv: unknown source ID {sid}")
                            continue
                        p, fields, digest = sources[sid]
                        if row.get("path") != p.relative_to(root).as_posix():
                            errors.append(f"{sid}: registry path mismatch")
                        for key in ("observed", "status", "effective"):
                            if row.get(key) != fields.get(key):
                                errors.append(f"{sid}: registry {key} mismatch")
                        if row.get("sha256") != digest:
                            errors.append(f"{sid}: raw SHA-256 mismatch (investigate before changing registry)")
                for sid in sorted(set(sources) - seen):
                    errors.append(f"registry.csv: missing {sid}")
            except (OSError, UnicodeError, csv.Error) as exc:
                errors.append(f"registry.csv: cannot read: {exc}")
    else:
        warnings.append("No registry.csv: raw hash integrity not checked (optional for minimal demo)")

    paths = [root / "AGENTS.md", root / "CHANGELOG.md"]
    for folder in ("wiki", "state"):
        if (root / folder).is_dir() and under(root / folder, root):
            paths.extend(sorted((root / folder).rglob("*.md")))
    paths += [p for p, _, _ in sources.values()]
    for p in paths:
        if not p.is_file() or not under(p, root) or p.is_symlink():
            if p.exists():
                errors.append(f"Unsafe Markdown path: {p.name}")
            continue
        try:
            body = p.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{p.name}: cannot read: {exc}")
            continue
        # Simple inline Markdown links only; not a full Markdown parser.
        # Ignore fenced code blocks and external URLs; no network access.
        body = re.sub(r"^\s*```[^\n]*\n.*?^\s*```\s*$", "", body, flags=re.M | re.S)
        for link in LINK.findall(body):
            if link.startswith("#"):
                continue
            try:
                parts = urlsplit(link.strip("<>"))
            except ValueError:
                errors.append(f"{p.relative_to(root)}: invalid link {link!r}")
                continue
            if parts.scheme or parts.netloc:
                continue
            if not parts.path:
                continue
            target = p.parent / unquote(parts.path)
            if not under(target, root) or not target.exists():
                errors.append(f"{p.relative_to(root)}: missing/out-of-scope link {link}")
    return errors, warnings, len(sources)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path, help="Workspace root (read-only)")
    args = parser.parse_args()
    errors, warnings, count = scan(args.workspace)
    for warning in warnings:
        print("WARN:", warning)
    for error in errors:
        print("ERROR:", error)
    print(f"{count} original source records checked; {len(errors)} errors; {len(warnings)} warnings.")
    print("Structural checks only: no semantic validation, actual authority verification, or security certification.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
