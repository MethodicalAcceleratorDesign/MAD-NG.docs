#!/usr/bin/env python3
# convert help pages (topics and their subtopics) of the dump to rst sections
# usage: help2mod.py dump title label intro topic1 [topic2 ...] > chapter.rst
import re, sys
dump, title, label, intro = sys.argv[1:5]; topics = sys.argv[5:]
txt = open(dump).read()
def esc(l): return re.sub(r"(\w)_(?=\W|$)", r"\1\\_", l.replace("\\","\\\\").replace("*","\\*").replace("|","\\|").replace("`","\\`"))
def dedent(b, n=2): return "\n".join(l[n:] if l.startswith(" "*n) else l for l in b.rstrip().split("\n"))
def para(b):
    res, lines, i = [], dedent(b).split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if re.match(r"\s{2,}\S", l) and not (res and (res[-1].startswith("- ") or res[-1].startswith("  "))):
            res += ["", "::", ""]
            while i < len(lines) and (re.match(r"\s{2,}", lines[i]) or not lines[i].strip()):
                res.append("    "+lines[i] if lines[i].strip() else ""); i += 1
            res.append(""); continue
        l = esc(l)
        if l.startswith("- "):
            if res and res[-1].strip() and not (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("")
            res.append(l)
        elif l.startswith("  ") and res and (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("  "+l.strip())
        else:
            if res and l.strip() and (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("")
            res.append(l.strip())
        i += 1
    return res
def code(b): return [".. code-block:: lua", ""] + ["    "+l if l.strip() else "" for l in dedent(b).split("\n")] + [""]
def section(name, body, ul):
    ss = dict(re.findall(r"(?ms)^([A-Z][A-Z ]+)\n(.*?)(?=^[A-Z][A-Z ]+\n|\Z)", body))
    out = [name, ul*len(name), ""]
    if "NAME" in ss and "--" in ss["NAME"]: out += [esc(ss["NAME"].strip().split("--",1)[1].strip()).capitalize()+".", ""]
    for k,t in (("SYNOPSIS",None),("DESCRIPTION",None),("RETURN VALUES","Return values:"),("RETURN VALUE","Return values:"),("ERRORS","Raised errors:"),("ERROR","Raised errors:"),("EXAMPLES","Examples:"),("USAGE","Usage:")):
        if k in ss and ss[k].strip():
            if t: out += [".. rubric:: "+t[:-1], ""]
            out += code(ss[k]) if k in ("SYNOPSIS","EXAMPLES","USAGE") else para(ss[k]) + [""]
    return out
out = [title, "="*len(title), ".. _%s:" % label, "", intro, ""]
for top in topics:
    m = re.search(r"\n(\d+) %s\n=+\n(.*?)(?=\n\d+ [^\n]+\n=+\n|\Z)" % re.escape(top), txt, re.S)
    if not m: sys.stderr.write("missing topic %s\n" % top); continue
    num, allb = m.group(1), m.group(2)
    parts = re.split(r"\n(%s\.[\d.]+) ([^\n]+)\n-+\n" % num, "\n"+allb)
    out += section(top, parts[0], "-")
    for i in range(1, len(parts), 3):
        sub, body = parts[i+1], parts[i+2]
        if body.strip().startswith("Same page as"): continue
        depth = parts[i].count(".")
        out += section(sub, body, "~" if depth == 1 else "^")
print("\n".join(re.sub(r"\n{3,}", "\n\n", "\n".join(out)).split("\n")))
