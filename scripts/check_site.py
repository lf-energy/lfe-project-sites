#!/usr/bin/env python3
"""Check a project site before review: colour contrast, adopters against the overview,
logo files, whether the overview has moved on since the copy was taken, and a clean build.

    python3 scripts/check_site.py seapath

Reads the overview from project-ecosystem ($ECOSYSTEM_REPO, default ~/Projects/project-ecosystem), LF Energy's
private repository. Without it (project maintainers, pull request checks) the overview checks are skipped and
the rest still run. Exits non-zero if anything fails.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = Path(os.environ.get("ECOSYSTEM_REPO", Path.home() / "Projects/project-ecosystem"))
problems = []


def fail(msg):
    problems.append(msg)
    print("  FAIL", msg)


def ok(msg):
    print("  ok  ", msg)


def skip(msg):
    print("  skip", msg)


def luminance(hexc):
    rgb = [int(hexc.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def toml_value(text, key):
    # Flat `key = "value"` lookups are all this needs; macOS's Python 3.9 has no tomllib.
    m = re.search(rf'^\s*{key}\s*=\s*"([^"]*)"', text, re.M)
    return m.group(1) if m else None


def org_names(path):
    # The data file is a flat list of "- name: X" entries; no YAML library needed.
    return [m.strip().strip('"') for m in re.findall(r"^- name:\s*(.+)$", path.read_text(), re.M)]


def org_logos(path):
    return re.findall(r"^\s+logo:\s*(\S+)", path.read_text(), re.M)


def public_adopters(overview):
    table = re.search(r"### Adoption\n\n(.*?)\n\n", overview, re.S)
    rows = [r.split("|")[1:-1] for r in table.group(1).splitlines()[2:]] if table else []
    return [c[0].strip() for c in rows if len(c) > 1 and c[1].strip().lower() == "yes"]


def main(project):
    site = ROOT / "sites" / project
    toml = (site / "hugo.toml").read_text()
    brand = {k: toml_value(toml, k) for k in ("primary", "primaryDeep", "secondaryText", "accent", "onAccent", "ink")}
    params = {k: toml_value(toml, k) for k in ("overview", "sourceCommit")}

    print("Contrast (WCAG AA needs 4.5:1 for body text)")
    pairs = [
        ("secondaryText on white (links, labels, accents)", brand.get("secondaryText"), "#FFFFFF", 4.5),
        ("primary on white (links, headings)", brand.get("primary"), "#FFFFFF", 4.5),
        ("ink on white (body text)", brand.get("ink"), "#FFFFFF", 7.0),
        ("onAccent on accent (primary buttons)", brand.get("onAccent"), brand.get("accent"), 4.5),
        ("white on primaryDeep (footer)", "#FFFFFF", brand.get("primaryDeep"), 4.5),
        ("white on primary (hero)", "#FFFFFF", brand.get("primary"), 4.5),
    ]
    for label, fg, bg, need in pairs:
        if not fg or not bg:
            fail(f"{label}: colour not set in [params.brand]")
            continue
        r = contrast(fg, bg)
        (ok if r >= need else fail)(f"{label}: {r:.1f}:1")

    print("Adopters")
    overview_path = REPO / (params["overview"] or f"projects/{project}/{project}.md")
    overview = overview_path.read_text() if overview_path.exists() else None
    have = org_names(site / "data/organizations.yaml")
    if overview is None:
        skip(f"overview not available ({overview_path}); adopters, verbatim fields, and source not compared")
        want = have
    else:
        want = public_adopters(overview)
    missing, extra = [n for n in want if n not in have], [n for n in have if n not in want]
    if overview is not None:
        (ok if not missing else fail)(f"{len(want)} Public: Yes rows in the overview"
                                      + (f"; missing from the site: {', '.join(missing)}" if missing else ""))
    if extra:
        fail(f"on the site but not Public: Yes in the overview: {', '.join(extra)}")
    logos = org_logos(site / "data/organizations.yaml")
    absent = [l for l in logos if not (site / "static" / l).exists()]
    (ok if not absent else fail)(f"{len(logos)} of {len(have)} have logos"
                                 + (f"; files not found: {', '.join(absent)}" if absent else ""))

    print("Verbatim fields (home page)")
    # The home page is content/_index.md, or one file per section in content/home/ with the banner text
    # coming from hugo.toml (tagline, description).
    home = "\n".join(f.read_text() for f in [site / "content/_index.md", site / "hugo.toml",
                                               *sorted((site / "content/home").glob("*.md"))] if f.exists())
    for field in (("Tagline", "Short description", "Long description") if overview else ()):
        m = re.search(rf"^### {field}\n\n(.+?)\n", overview, re.M)
        value = m.group(1).strip() if m else None
        if not value:
            fail(f"{field} not found in the overview")
        elif value in home:
            ok(f"{field} matches the overview")
        else:
            fail(f"{field} on the home page differs from the overview; copy it verbatim")

    print("Source")
    commit = params.get("sourceCommit")
    if overview is None:
        skip("overview not available")
    elif not commit:
        fail("sourceCommit not set in hugo.toml [params]")
    else:
        rel = overview_path.relative_to(REPO)
        log = subprocess.run(["git", "-C", str(REPO), "log", "--format=%h %ad %s", "--date=short",
                              f"{commit}..main", "--", str(rel)], capture_output=True, text=True)
        if log.returncode:
            fail(f"git log failed: {log.stderr.strip()}")
        elif log.stdout.strip():
            fail(f"overview changed since {commit}; review and update the copy:\n        "
                 + log.stdout.strip().replace("\n", "\n        "))
        else:
            ok(f"overview unchanged since {commit}")

    print("Build")
    b = subprocess.run(["hugo", "--minify", "--cleanDestinationDir", "--printPathWarnings"],
                       cwd=site, capture_output=True, text=True)
    warnings = [l for l in (b.stdout + b.stderr).splitlines() if re.search(r"\b(WARN|ERROR)\b", l)]
    (ok if b.returncode == 0 and not warnings else fail)(
        "hugo build clean" if b.returncode == 0 and not warnings else "hugo: " + "; ".join(warnings or [b.stderr.strip()]))

    print(f"\n{len(problems)} problem(s)" if problems else "\nAll checks passed")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
