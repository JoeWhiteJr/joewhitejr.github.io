"""Build an anonymized link graph of the Obsidian vault for the portfolio site.

Only allowlisted project hubs get labels; every other note is an unlabeled dot
colored by its top-level folder. Private folders are skipped entirely.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

VAULT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
SKIP_PARTS = {"redline", "Daily", "0-Inbox", "tasks", "Templates", ".obsidian", "People", "Me", "4-Archive"}
LABELED = {
    "Pathfinder", "Market Mover", "Special Sprinkle Sauce", "Second Brain", "Growth Summit",
    "MBLEx Study App", "Report Template System", "Writing Fingerprint", "Apex Lab", "OOA Replication",
    "UVRL Site", "Ai Dev Course", "RAG", "Claude Plugins", "Claude Memory", "Daisy Server",
}
DISPLAY = {"Pathfinder": "Pathy", "Special Sprinkle Sauce": "Wasden Watch", "Ai Dev Course": "AI Dev Course", "UVRL Site": "Research Lab Site"}
MAX_NODES = 1100
REDLINE_TAG_RE = re.compile(r"^\s*(tags:.*redline|-\s*redline\s*$)", re.MULTILINE)
LINK_RE = re.compile(r"\[\[([^\]|#]+)")
SOURCE_RE = re.compile(r"^\s*-\s*(raw/\S+\.md)\s*$", re.MULTILINE)

notes = {}
for path in VAULT.rglob("*.md"):
    rel = path.relative_to(VAULT)
    if SKIP_PARTS & set(rel.parts) or REDLINE_TAG_RE.search(path.read_text(errors="ignore")[:800]):
        continue
    group = "/".join(rel.parts[:2]) if rel.parts[0] == "raw" and len(rel.parts) > 2 else (rel.parts[0] if len(rel.parts) > 1 else "root")
    notes[path.stem] = (group, path)

edges = set()
for stem, (_, path) in notes.items():
    text = path.read_text(errors="ignore")
    for target in LINK_RE.findall(text) + SOURCE_RE.findall(text):
        target = Path(target.strip()).stem if target.endswith(".md") else Path(target.strip()).name
        if target in notes and target != stem:
            edges.add(tuple(sorted((stem, target))))

degree = Counter()
for a, b in edges:
    degree[a] += 1
    degree[b] += 1
keep = {n for n, _ in degree.most_common(MAX_NODES)} | (LABELED & set(notes))
ids = {name: i for i, name in enumerate(sorted(keep))}
nodes = [
    {"id": ids[n], "group": notes[n][0], "deg": degree[n],
     **({"label": DISPLAY.get(n, n)} if n in LABELED else {})}
    for n in sorted(keep)
]
links = [{"source": ids[a], "target": ids[b]} for a, b in edges if a in keep and b in keep]
OUT.write_text(json.dumps({"nodes": nodes, "links": links}, separators=(",", ":")))
print(f"{len(notes)} notes scanned, {len(nodes)} nodes, {len(links)} links, groups={Counter(n['group'] for n in nodes)}")
