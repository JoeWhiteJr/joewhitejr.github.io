"""Bundle the site into one self-contained HTML file (images inlined, graph data embedded).

Usage: python3 scripts/bundle.py <output.html>
"""
import base64
import json
import mimetypes
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
out_path = Path(sys.argv[1])

def data_uri(rel: str) -> str:
    path = ROOT / rel
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

graph = (ROOT / "assets/graph.json").read_text()
brain = (ROOT / "brain.html").read_text()
fetch_line = 'const GRAPH = await (await fetch("assets/graph.json")).json();'
assert fetch_line in brain
brain = brain.replace(fetch_line, f"const GRAPH = {graph};")

page = (ROOT / "index.html").read_text()
page = re.sub(r'src="(assets/[^"]+\.(?:jpg|png))"', lambda m: f'src="{data_uri(m.group(1))}"', page)
page = page.replace('loading="lazy"', "")
iframe_old = '<iframe src="brain.html"'
assert iframe_old in page
page = page.replace(iframe_old, '<iframe id="brain-frame"')
# "</script>" inside the string would end the outer script tag; "<\/" is the same string in JS.
brain_js = json.dumps(brain).replace("</", "<\\/")
loader = (
    "<script>\n"
    f"const brainHtml = {brain_js};\n"
    'document.getElementById("brain-frame").src = URL.createObjectURL(new Blob([brainHtml], { type: "text/html" }));\n'
    "</script>\n"
)
page = page.replace("</body>", loader + "</body>")
out_path.write_text(page)
print(f"wrote {out_path} ({out_path.stat().st_size / 1e6:.2f} MB)")
