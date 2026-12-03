"""Render the template-generated lesson plan (outputs/4-template.md) as a standalone HTML page, the equivalent of the
Claude Artifact the guide produces. No dependencies: a tiny Markdown subset (headings, bullets, numbered lists, bold, tables)."""
import html, pathlib, re
src = pathlib.Path("outputs/4-template.md").read_text()
body = src.split("response", 1)[1].split("\n", 1)[1] if "response" in src else src
def inline(t): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(t))
out, mode = [], None
for line in body.splitlines():
    s = line.strip()
    m = re.match(r"(#{1,6})\s+(.*)", s); li = re.match(r"(?:[-*]|\d+[.)])\s+(.*)", s)
    if mode == "table" and not s.startswith("|"): out.append("</table>"); mode = None
    if mode == "ul" and not li: out.append("</ul>"); mode = None
    if m: out.append(f"<h{min(len(m.group(1))+1,6)}>{inline(m.group(2))}</h{min(len(m.group(1))+1,6)}>")
    elif s.startswith("|"):
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c): continue
        if mode != "table": out.append("<table>"); mode = "table"
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
    elif li:
        if mode != "ul": out.append("<ul>"); mode = "ul"
        out.append(f"<li>{inline(li.group(1))}</li>")
    elif s: out.append(f"<p>{inline(s)}</p>")
if mode: out.append("</ul>" if mode == "ul" else "</table>")
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Lesson plan</title>
<style>body{{font-family:system-ui,sans-serif;max-width:820px;margin:2rem auto;padding:0 1rem;line-height:1.5;color:#1f2937}}
h1,h2,h3{{color:#4338ca}}table{{border-collapse:collapse;width:100%}}td{{border:1px solid #ddd;padding:.4rem}}
.badge{{display:inline-block;background:#eef2ff;color:#4338ca;border-radius:999px;padding:.1rem .6rem;font-size:.8rem}}</style></head>
<body><span class="badge">Generated from prompts/4-template.md</span><h1>Lesson plan: Cloud computing</h1>
{chr(10).join(out)}</body></html>"""
pathlib.Path("artifact").mkdir(exist_ok=True)
pathlib.Path("artifact/lesson-plan.html").write_text(page)
print("wrote artifact/lesson-plan.html", len(page), "bytes")
