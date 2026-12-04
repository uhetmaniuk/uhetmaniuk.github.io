#!/usr/bin/env python3
"""Convert a BibTeX file into entries for _data/publications.yml.

Usage:
    python3 scripts/bib2yaml.py mypubs.bib > /tmp/pubs.yml
    # review, then paste into _data/publications.yml

Google Scholar: select all articles on your profile -> Export -> BibTeX.
Only the standard library is used.
"""
import re
import sys

TYPE_MAP = {
    "article": "journal",
    "inproceedings": "conference",
    "conference": "conference",
    "proceedings": "conference",
    "incollection": "chapter",
    "inbook": "chapter",
    "book": "chapter",
    "techreport": "report",
    "report": "report",
    "phdthesis": "thesis",
    "mastersthesis": "thesis",
}

LATEX = [
    (r"\'e", "é"), (r"\'E", "É"), (r"\`e", "è"), (r"\`a", "à"), (r'\"o', "ö"),
    (r'\"u', "ü"), (r'\"a', "ä"), (r"\^o", "ô"), (r"\^e", "ê"), (r"\c{c}", "ç"),
    (r"\c c", "ç"), (r"\&", "&"), ("--", "–"), ("~", " "),
]


def clean(s):
    for a, b in LATEX:
        s = s.replace(a, b)
    s = re.sub(r"\\[a-zA-Z]+\s*", "", s)  # drop remaining commands like \textit
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


def parse_entries(text):
    """Yield (entrytype, fields) for each @type{key, ...} block."""
    i = 0
    while True:
        m = re.compile(r"@(\w+)\s*\{").search(text, i)
        if not m:
            return
        etype = m.group(1).lower()
        depth, j = 1, m.end()
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body = text[m.end():j - 1]
        i = j
        if etype in ("comment", "string", "preamble"):
            continue
        body = body.split(",", 1)[1] if "," in body else ""
        fields, k = {}, 0
        while k < len(body):
            fm = re.compile(r"\s*([\w-]+)\s*=\s*").match(body, k)
            if not fm:
                break
            name, k = fm.group(1).lower(), fm.end()
            if k < len(body) and body[k] == "{":
                depth, s = 1, k + 1
                k += 1
                while k < len(body) and depth:
                    depth += {"{": 1, "}": -1}.get(body[k], 0)
                    k += 1
                val = body[s:k - 1]
            elif k < len(body) and body[k] == '"':
                e = body.index('"', k + 1)
                val, k = body[k + 1:e], e + 1
            else:
                vm = re.compile(r"[^,]*").match(body, k)
                val, k = vm.group(0), vm.end()
            fields[name] = val.strip()
            cm = re.compile(r"\s*,?").match(body, k)
            k = cm.end()
        yield etype, fields


def short_name(author):
    author = clean(author)
    if "," in author:
        last, first = [p.strip() for p in author.split(",", 1)]
    else:
        parts = author.split()
        last, first = parts[-1], " ".join(parts[:-1])
    initials = " ".join(
        "-".join(h[0] + "." for h in p.split("-") if h)
        for p in re.split(r"[\s.]+", first) if p)
    return f"{initials} {last}".strip()


def authors_str(raw):
    names = [short_name(a) for a in re.split(r"\s+and\s+", raw) if a.strip()]
    if len(names) <= 1:
        return "".join(names)
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + ", and " + names[-1]


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(path):
    text = open(path, encoding="utf-8").read()
    out = []
    for etype, f in parse_entries(text):
        venue = (f.get("journal") or f.get("booktitle") or f.get("institution")
                 or f.get("school") or f.get("publisher") or "")
        details = ""
        if f.get("volume"):
            details = f["volume"] + (f"({f['number']})" if f.get("number") else "")
        if f.get("pages"):
            details += (", " if details else "pp. ") + clean(f["pages"])
        entry = [
            f"- type: {TYPE_MAP.get(etype, 'journal')}",
            f"  year: {re.sub(r'[^0-9]', '', f.get('year', '0'))[:4] or 0}",
            f"  authors: {q(authors_str(f.get('author', '')))}",
            f"  title: {q(clean(f.get('title', '')))}",
            f"  venue: {q(clean(venue))}",
        ]
        if details:
            entry.append(f"  details: {q(details)}")
        if f.get("doi"):
            entry.append(f"  doi: {q(re.sub(r'^https?://(dx\\.)?doi\\.org/', '', f['doi']))}")
        if f.get("eprint") and "arxiv" in (f.get("archiveprefix", "") + f.get("eprinttype", "")).lower():
            entry.append(f"  arxiv: {q(f['eprint'])}")
        if f.get("url") and not f.get("doi"):
            entry.append(f"  url: {q(f['url'])}")
        out.append("\n".join(entry))
    print("\n\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
