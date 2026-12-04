#!/usr/bin/env python3
"""Build the knowledge base site: one self-contained HTML page from docs/kb.

The pages are the Markdown files in docs/kb plus the lane cards that docs/kb/site/home.yaml lists;
the home page's tracks and workflow, and the status page's board, come from home.yaml too; the layout is
docs/kb/site/template.html. Links between pages on the site become in-page links; links to other
files in the repository become GitHub links. Interactive diagrams come from
docs/kb/site/diagrams.yaml. Every page id and code path is checked at build time.

    python scripts/build_kb_site.py --out site/index.html

Needs PyYAML. The page renders Markdown in the browser (marked, from cdnjs).
Exit codes: 0 built, 1 a page or the template is missing or broken, 2 bad arguments.
"""

import argparse
import base64
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "docs" / "kb"
SITE = KB / "site"
GITHUB = "https://github.com/b-it-bots/mas_domestic_robotics"
BRANCH = "noetic"  # the default branch; links to files point here
# True while the docs are a proposal that is not in the repository yet: links to repository
# files that are not site pages are shown as plain text, and source links are hidden.
PREVIEW = False
STATUS_KINDS = {"ready", "measured", "planned", "wait", "legal"}
DIAGRAM_MARK = re.compile(r"<!-- diagram: ([a-z0-9-]+) -->[ \t]*\n+```[^\n]*\n.*?\n```", re.S)
# Lane paths that are not shown as code tags on a lane card: documents and package plumbing.
_NOT_CODE = re.compile(
    r"(^docs/|package-lock\.json$|package\.json$|tsconfig\.json$|\.config\.[jt]s$)"
)
_TEST = re.compile(r"(/tests?/|\.test\.ts$|\.spec\.ts$|(^|/)test_[^/]+\.py$|\.helpers\.ts$)")


def relink(md: str, page_path: str, by_path: dict[str, str]) -> str:
    """Links to pages that are on the site become `#page-id`; links to other repository files
    become GitHub links (tree for a directory, blob for a file). Paths are from the repo root."""
    base = Path(page_path).parent.as_posix()

    def fix(m: re.Match[str]) -> str:
        text, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        path, _, frag = target.partition("#")
        repo_rel = _normalise(f"{base}/{path}")
        if repo_rel in by_path:
            return f"[{text}](#{by_path[repo_rel]})"
        if PREVIEW:
            return f"`{text}`" if "/" in text or "." in text else text
        kind = "tree" if (ROOT / repo_rel).is_dir() else "blob"
        url = f"{GITHUB}/{kind}/{BRANCH}/{repo_rel}" + (f"#{frag}" if frag else "")
        return f"[{text}]({url})"

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", fix, md)


def _normalise(path: str) -> str:
    parts: list[str] = []
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            continue
        parts.append(part)
    return "/".join(parts)


def code_link(path: str) -> dict[str, str]:
    """A GitHub link for a repository path: `dir/**` and directories open the tree, files the blob.
    A path that does not exist raises ValueError, so a moved file breaks the build, not a link.
    A `*` in the last segment (lanes.yaml's `routers/merchant*.py`) shows the pattern and opens its
    folder; it must match at least one file."""
    head, _, last = path.rpartition("/")
    if "*" in last and "*" not in head and not path.endswith("/**"):
        if not any(p.is_file() for p in (ROOT / head).glob(last)):
            raise ValueError(f"code path {path!r} matches no file")
        return {"path": path, "url": f"{GITHUB}/tree/{BRANCH}/{head}"}
    clean = path[:-3] if path.endswith("/**") else path.rstrip("/")
    target = ROOT / clean
    if not target.exists():
        raise ValueError(f"code path {path!r} does not exist")
    kind = "tree" if target.is_dir() else "blob"
    return {"path": clean + ("/" if kind == "tree" else ""), "url": f"{GITHUB}/{kind}/{BRANCH}/{clean}"}


def lane_code(card: str) -> tuple[list[str], list[str]]:
    """The code and test paths of the lane whose card is `card`, from lanes.yaml."""
    lanes = yaml.safe_load((ROOT / "lanes.yaml").read_text(encoding="utf-8"))["lanes"]
    for lane in lanes.values():
        if lane.get("card") == card:
            paths = [p for p in lane["paths"] if not _NOT_CODE.search(p)]
            return [p for p in paths if not _TEST.search(p)], [p for p in paths if _TEST.search(p)]
    return [], []


def diagrams(page_ids: set[str]) -> dict[str, Any]:
    """diagrams.yaml, checked: node ids unique, cells free, edges between known nodes and, when they
    turn a corner, between neighbouring columns; every page id on the site; every code path real."""
    raw: dict[str, Any] = yaml.safe_load((SITE / "diagrams.yaml").read_text(encoding="utf-8"))
    out = {}
    for name, d in raw.items():
        nodes = {}
        cells = set()
        for n in d["nodes"]:
            if n["id"] in nodes:
                raise ValueError(f"diagram {name}: node {n['id']!r} listed twice")
            if (n["col"], n["row"]) in cells:
                raise ValueError(f"diagram {name}: two nodes in cell {n['col']},{n['row']}")
            if not 0 <= n["col"] < len(d["zones"]):
                raise ValueError(f"diagram {name}: node {n['id']!r} is outside the zones")
            cells.add((n["col"], n["row"]))
            for pid in n.get("pages", []):
                if pid not in page_ids:
                    raise ValueError(
                        f"diagram {name}: node {n['id']!r} links to unknown page {pid!r}"
                    )
            nodes[n["id"]] = {**n, "code": [code_link(p) for p in n.get("code", [])]}
        steps = []
        for st in d["steps"]:
            edges = []
            for e in st["edges"]:
                if len(e) not in (3, 4) or e[0] not in nodes or e[1] not in nodes:
                    raise ValueError(f"diagram {name}: bad edge {e!r}")
                a, b = nodes[e[0]], nodes[e[1]]
                if a["col"] != b["col"] and a["row"] != b["row"] and abs(a["col"] - b["col"]) != 1:
                    raise ValueError(f"diagram {name}: edge {e[0]}->{e[1]} skips a column")
                edges.append(
                    {"from": e[0], "to": e[1], "label": str(e[2]), "dy": e[3] if len(e) == 4 else 0}
                )
            steps.append({"title": st["title"], "text": st["text"], "edges": edges})
        out[name] = {
            "title": d["title"],
            "zones": d["zones"],
            "nodes": list(nodes.values()),
            "steps": steps,
        }
    return out


_SPAN = re.compile(r"`([^`\s]+)`")
# Where a short path in a page is looked for, in order: from the repository root, then from the
# usual source roots, so `routers/voice.py` on an agent page still finds its file.
_BASES = (
    "",
    "core/",
    "transport/",
    "robots/",
    "tools/",
    "scripts/",
)


def inline_paths(md: str) -> dict[str, str]:
    """GitHub links for the code spans in a page that name a real file or folder, keyed by the
    span's text. A span that names nothing in the repository is left as plain code."""
    found: dict[str, str] = {}
    for token in dict.fromkeys(_SPAN.findall(md)):
        bare = token[:-3] if token.endswith("/**") else token.rstrip("/")
        head, _, last = bare.rpartition("/")
        if head and "*" in last and "*" not in head:
            bare = head  # deploy/alerts/*.yml: link the folder
        if "/" not in token and "." not in bare:
            continue
        if any(c in bare for c in "<>*{}$:=()@") or bare.startswith(("/", "./", "..", "http")):
            continue
        for base in _BASES:
            if (ROOT / base / bare).exists():
                found[token] = code_link(base + bare)["url"]
                break
    return found


def place_diagrams(md: str, known: dict[str, Any]) -> str:
    """Swap each marked code block for the diagram's mount point."""

    def swap(m: re.Match[str]) -> str:
        if m.group(1) not in known:
            raise ValueError(f"page asks for unknown diagram {m.group(1)!r}")
        return f'<div class="flow" data-flow="{m.group(1)}"></div>'

    return DIAGRAM_MARK.sub(swap, md)


BENCHMARKS_MD = KB / "benchmarks.md"
BENCHMARKS_HEADING = "## Current scores"
_ROBOT = {"hsr": "HSR", "sim": "simulation", "data": "no robot"}
_BETTER = {"higher": "higher is better", "lower": "lower is better", "pass": "must pass"}


def benchmarks_table() -> str:
    """The Current scores section of benchmarks.md, generated from benchmarks.yaml."""
    raw = yaml.safe_load((KB / "benchmarks.yaml").read_text(encoding="utf-8"))
    rows = raw["benchmarks"]
    lines = [BENCHMARKS_HEADING, ""]
    for lane in dict.fromkeys(r["lane"] for r in rows):
        lines += [
            f"### {lane}",
            "",
            "| Measure | Measured on | Current best | Better | Limit | Measured | Command |",
        ]
        lines.append("|---|---|---|---|---|---|---|")
        for r in rows:
            if r["lane"] != lane:
                continue
            if r["better"] not in _BETTER:
                raise ValueError(
                    f"benchmark {r['measure']!r}: better must be higher, lower or pass"
                )
            if r["current"] is None:
                current = "**no baseline yet**"
                when = "—"
            else:
                current = f"{r['current']} {r['unit']}".strip()
                when = f"{r['measured']}, `{r['commit']}`"
            cells = [
                r["measure"],
                _ROBOT[r["robot"]],
                current,
                _BETTER[r["better"]],
                r["limit"],
                when,
                f"`{r['command']}`",
            ]
            lines.append("| " + " | ".join(str(c).replace("|", "\\|") for c in cells) + " |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def sync_benchmarks() -> bool:
    """Write the generated table into benchmarks.md; True when the file changed."""
    text = BENCHMARKS_MD.read_text(encoding="utf-8")
    head = text.split(BENCHMARKS_HEADING, 1)[0]
    new = head + benchmarks_table()
    if new == text:
        return False
    BENCHMARKS_MD.write_text(new, encoding="utf-8", newline="\n")
    return True


def site_pages(home: dict[str, Any]) -> list[dict[str, Any]]:
    """Every page in menu order: the knowledge base (Start, Workflow, Tracks, Robots), then Modules
    (one group per lane, opening with its card), then Engineering guides, then Reference."""
    kb = [{**p, "path": f"docs/kb/{p['file']}"} for p in home["pages"]]
    pages = [p for p in kb if p["section"] != "Reference"]
    for f in home.get("features", []):
        code, tests = lane_code(f["card"])
        pages.append(
            {
                "id": f["id"],
                "title": "Overview",
                "path": f["card"],
                "section": "Modules",
                "group": f["title"],
                "code": f.get("code", code),
                "tests": f.get("tests", tests),
            }
        )
        for p in f["pages"]:
            pages.append({**p, "section": "Modules", "group": f["title"]})
    for g in home.get("guides", []):
        pages.append({**g, "section": "Engineering guides"})
    pages += [p for p in kb if p["section"] == "Reference"]
    return pages


def build() -> str:
    home: dict[str, Any] = yaml.safe_load((SITE / "home.yaml").read_text(encoding="utf-8"))
    pages = site_pages(home)
    by_path = {p["path"]: p["id"] for p in pages}
    if len(by_path) != len(pages) or len({p["id"] for p in pages}) != len(pages):
        raise ValueError("a page id or path is listed twice in home.yaml")
    flows = diagrams({p["id"] for p in pages})
    docs = {}
    for p in pages:
        md = (ROOT / p["path"]).read_text(encoding="utf-8")
        docs[p["id"]] = {
            "md": place_diagrams(relink(md, p["path"], by_path), flows),
            "src": f"{GITHUB}/blob/{BRANCH}/{p['path']}",
            "code": [code_link(c) for c in p.get("code", [])],
            "tests": [code_link(c) for c in p.get("tests", [])],
            "paths": inline_paths(md),
        }
    for s in home["status"]:
        if s["kind"] not in STATUS_KINDS:
            raise ValueError(f"status kind {s['kind']!r} is not one of {sorted(STATUS_KINDS)}")
    page_ids = {p["id"] for p in pages}
    learn = []
    for q in home.get("learning_path", []):
        if q["page"] not in page_ids:
            raise ValueError(f"learning_path names unknown page {q['page']!r}")
        learn.append({"to": q["page"], "note": q["note"]})
    data = {
        "learn": learn,
        "pages": [
            {k: p[k] for k in ("id", "title", "section", "group") if p.get(k) is not None}
            for p in pages
        ],
        "docs": docs,
        "flows": flows,
        "teams": home["teams"],
        "status": home["status"],
        "branch": BRANCH,
        "life": home["workflow"],
        "preview": PREVIEW,
        "paths": [
            {"title": q["title"], "note": q["note"], "to": q["page"]} for q in home["quick_links"]
        ],
    }
    template = (SITE / "template.html").read_text(encoding="utf-8")
    logo = (
        "data:image/png;base64,"
        + base64.b64encode((SITE / "logo.png").read_bytes()).decode()
    )
    page = template.replace("/*__DATA__*/", json.dumps(data).replace("</", "<\\/")).replace(
        "__LOGO__", logo
    )
    if "__LOGO__" in page or "/*__DATA__*/" in page:
        raise ValueError("template placeholders left unfilled")
    return page


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--out", help="where to write index.html")
    parser.add_argument(
        "--sync-benchmarks", action="store_true", help="regenerate the table in benchmarks.md"
    )
    parser.add_argument(
        "--preview", action="store_true", help="the docs are not in the repository yet"
    )
    args = parser.parse_args(argv)
    global PREVIEW
    PREVIEW = args.preview
    if args.sync_benchmarks:
        print("benchmarks.md updated" if sync_benchmarks() else "benchmarks.md already current")
        if not args.out:
            return 0
    if not args.out:
        parser.error("--out is required")
    try:
        page = build()
    except (OSError, KeyError, ValueError, yaml.YAMLError) as exc:
        print(f"build failed: {type(exc).__name__}: {exc}")
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(page, encoding="utf-8", newline="\n")
    tmp.replace(out)
    print(f"built {out} ({len(page)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
