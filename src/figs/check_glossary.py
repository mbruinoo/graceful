#!/usr/bin/env python3
"""Keeps GLOSSARY.md in order. Usage, from the top folder: python3 src/figs/check_glossary.py [--toc]
Checks: every #link and every file link exists, no heading twice, every entry has a picture or a link to an entry with one.
--toc rewrites the table of contents (between the two marks) from the headings."""
import os, re, sys
P = "GLOSSARY.md"; s = open(P).read()
def slug(h): return re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
if "--toc" in sys.argv:
    out, g = [], None
    for h, t in re.findall(r"^(##?) (.+)$", s.split("<!-- end of contents -->")[1], re.M):
        if h == "#": g = t; out.append([t, []])
        else: out[-1][1].append(f"[{t}](#{slug(t)})")
    toc = "\n\n".join(f"**[{t}](#{slug(t)})**: " + " ·\n".join(" · ".join(l[i:i + 6]) for i in range(0, len(l), 6)) for t, l in out)
    a, b = s.split("<!-- contents -->"); s = a + "<!-- contents -->\n\n" + toc + "\n\n<!-- end of contents -->" + b.split("<!-- end of contents -->")[1]; open(P, "w").write(s)
heads = re.findall(r"^##? (.+)$", s, re.M); ids = [slug(h) for h in heads]; bad = [f"heading twice: {h}" for h in set(ids) if ids.count(h) > 1]
for l in re.findall(r"\]\(([^)]+)\)", s):
    if l.startswith("#"):
        if l[1:] not in ids: bad.append("no such heading: " + l)
    elif not l.startswith("http") and not os.path.exists(l.split("#")[0]): bad.append("no such file: " + l)
body = {slug(t): b for t, b in re.findall(r"^## (.+)\n((?:(?!^##? ).*\n?)*)", s, re.M)}
pic = {k for k, b in body.items() if "![" in b}
none = [k for k, b in body.items() if k not in pic and not set(re.findall(r"\(#([^)]+)\)", b)) & pic]
used = set(re.findall(r"figures/(gloss_\w+\.png)", s)); left = [f for f in sorted(os.listdir("figures")) if f.startswith("gloss_") and f not in used]
print(len(body), "entries,", len(pic), "with their own picture"); print("no picture within one click:", none or "none"); print("pictures not used:", left or "none")
print("\n".join(bad) or "all links good"); sys.exit(bool(bad))
