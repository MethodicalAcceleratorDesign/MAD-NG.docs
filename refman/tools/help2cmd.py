#!/usr/bin/env python3
# convert a command help page (from the help dump) to a refman chapter
# usage: help2cmd.py dump topic title label > mad_cmd_xxx.rst ; dump from: mad -e "help('**', 'dump.txt')"
import re, sys
dump, topic, title, label = sys.argv[1:5]
txt = open(dump).read()
m = re.search(r"\n\d+ %s\n=+\n(.*?)(?=\n\d+ [^\n]+\n=+\n|\Z)" % re.escape(topic), txt, re.S)
page = re.split(r"\n\d+\.\d+ [^\n]+\n-+\n", m.group(1))[0] # main page only
sec = dict(re.findall(r"(?ms)^([A-Z][A-Z ]+)\n(.*?)(?=^[A-Z][A-Z ]+\n|\Z)", page))
def dedent(b, n=2): return "\n".join(l[n:] if l.startswith(" "*n) else l for l in b.rstrip().split("\n"))
name = sec["NAME"].strip().split("--",1)[1].strip()
out = [title, "="*len(title), ".. _ch.cmd.%s:" % label, "",
       "The :var:`%s` command is used to %s." % (topic, name), "",
       "Command synopsis", "----------------", "",
       ".. code-block:: lua", "    :caption: Synopsis of the :var:`%s` command with default setup." % topic,
       "    :name: fig-%s-synop" % label, ""]
syn = dedent(sec["SYNOPSIS"])
out += ["    "+l for l in syn.split("\n")] + [""]
out += ["The :var:`%s` command supports the following attributes:" % topic, ""]
for l in syn.split("\n"):
    a = re.match(r"\s+([A-Za-z_0-9]+)=(.*?),\s+--\s*(.*)$", l)
    if a:
        k, v, c = a.groups()
        c = c[0].upper()+c[1:]
        if "required" in c:
            c = re.sub(r"\s*\(required\)", "", c)
            out += ["**%s**" % k, "    %s. (no default, required)." % c.rstrip('.'), ""]
        else:
            out += ["**%s**" % k, "    %s. (default: :literal:`%s`)." % (c.rstrip('.'), v), ""]
def esc(l): return re.sub(r"(\w)_(?=\W|$)", r"\1\\_", l.replace("\\","\\\\").replace("*","\\*").replace("|","\\|").replace("`","\\`"))
def para(b):
    res, lines, i = [], dedent(b).split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if re.match(r"\s{4,}\S", l) and not (res and (res[-1].startswith("- ") or res[-1].startswith("  "))):
            res += ["", "::", ""]
            while i < len(lines) and (re.match(r"\s{4,}", lines[i]) or not lines[i].strip()):
                res.append("    "+lines[i].strip() if lines[i].strip() else ""); i += 1
            res.append(""); continue
        l = esc(l) if not re.match(r"\s{4,}\S", l) else l
        if l.startswith("- "):
            if res and res[-1].strip() and not (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("")
            res.append(l)
        elif l.startswith("  ") and res and (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("  "+l.strip())
        else:
            if res and l.strip() and (res[-1].startswith("- ") or res[-1].startswith("  ")): res.append("")
            res.append(l.strip())
        i += 1
    return res
out += ["Description", "-----------", ""] + para(sec["DESCRIPTION"]) + [""]
for s,t in (("RETURN VALUES","Return values"),("ERRORS","Raised errors")):
    if s in sec: out += [t, "-"*len(t), ""] + para(sec[s]) + [""]
if "EXAMPLES" in sec:
    out += ["Examples", "--------", "", ".. code-block:: lua", ""] + ["    "+l if l.strip() else "" for l in dedent(sec["EXAMPLES"]).split("\n")] + [""]
# subtopics (sections num.k) as sections
num = re.search(r"\n(\d+) %s\n=+\n" % re.escape(topic), txt).group(1)
for sm in re.finditer(r"\n(%s\.\d+) ([^\n]+)\n-+\n(.*?)(?=\n\d+(?:\.\d+)* [^\n]+\n[=-]+\n|\Z)" % num, txt, re.S):
    sname, sbody = sm.group(2), sm.group(3)
    if "Same page as" in sbody[:80]: continue
    ss = dict(re.findall(r"(?ms)^([A-Z][A-Z ]+)\n(.*?)(?=^[A-Z][A-Z ]+\n|\Z)", sbody))
    t = sname[len(topic)+1:].strip().capitalize()
    out += [t, "-"*len(t), ""]
    if "NAME" in ss: out += [esc(ss["NAME"].strip().split("--",1)[-1].strip().capitalize())+".", ""]
    for k in ("SYNOPSIS",):
        if k in ss: out += [".. code-block:: lua", ""] + ["    "+l if l.strip() else "" for l in dedent(ss[k]).split("\n")] + [""]
    if "DESCRIPTION" in ss: out += para(ss["DESCRIPTION"]) + [""]
    if "EXAMPLES" in ss: out += [".. code-block:: lua", ""] + ["    "+l if l.strip() else "" for l in dedent(ss["EXAMPLES"]).split("\n")] + [""]
print("\n".join(re.sub(r"\n{3,}", "\n\n", "\n".join(out)).split("\n")))
