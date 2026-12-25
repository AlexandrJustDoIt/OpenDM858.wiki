#!/usr/bin/env python3
# Copyright (C) 2026 OpenDM858
# SPDX-License-Identifier: GPL-2.0-or-later
"""check.py: the wiki's checks. Run in the wiki's folder:

  python3 tools/check.py --repo ../OpenDM858             links, repo links, on-screen names, house rules
  python3 tools/check.py --repo ../OpenDM858 --stale     the pages whose sources changed since their review
  python3 tools/check.py --repo ../OpenDM858 --shots DIR the pictures against freshly made ones (wiki-NAME.png)
  python3 tools/check.py --scpi HOST:PORT                the SCPI page's examples against a meter or --serve

The repo is the main repository's clone; what the pages say is checked against its --ref (upstream/develop).
Exit status 1 when anything is found. Maintaining-the-documentation says what each check is for.
"""

import argparse
import io
import os
import re
import socket
import subprocess
import sys
import tarfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/AlexandrJustDoIt/OpenDM858"
SPECIAL = {"_Sidebar", "_Footer"}
# where the meter's texts are: a name the screen shows is a string in one of these
TEXT_DIRS = ["src/meter/src", "src/meter/ui", "src/dmm/src", "src/hal/src", "src/remote/src"]
LINE_MAX = 120

# what a page never says (each: a pattern over the prose, and why)
RULES = [
    (r"\b192\.168\.1\.\d+", "a private address: use 192.0.2.10 or <meter>"),
    (r"\b[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}\b", "a MAC address"),
    (r"\b[\w.+-]+@[\w-]+\.[A-Za-z]{2,}\b", "an e-mail address"),
    (r"\bmA jack\b", "the meter has one current jack: the A jack"),
    (r"\+ ?12 ?V\b", "drawings say +V"),
    (r"\b(?:since|as of|from) (?:v|version |release )\d", "a version tombstone"),
    (r"\b(?:new in|previously|formerly|no longer|used to be)\b", "a version tombstone"),
    (r"(?<!Android )(?<!Linux )\bv?\d+\.\d+\.\d+(?:-\w+)?\b(?!\.\d)", "a version number: dynamic data"),
    (r"\b(?:TODO|TBD|FIXME|XXX)\b", "unfinished text"),
]


def git(repo, *args, binary=False):
    out = subprocess.run(["git", "-C", repo, *args], capture_output=True, check=False)
    if binary:
        return out.returncode, out.stdout
    return out.returncode, out.stdout.decode("utf-8", "replace")


class Page:
    def __init__(self, name, text):
        self.name = name
        self.lines = text.split("\n")
        self.prose = []  # (line number, text) outside code fences, inline code blanked
        self.anchors = set()
        self.links = []  # (line number, target)
        self.images = []  # (line number, source)
        self.italics = []  # (line number, phrase)
        self.parse()

    def parse(self):
        fenced = False
        seen = {}
        for n, raw in enumerate(self.lines, 1):
            if raw.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            # the targets first: a URL's underscores and stars are no markup
            for m in re.finditer(r"(!?)\[((?:[^\]\\]|\\.)*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", raw):
                (self.images if m.group(1) else self.links).append((n, m.group(3)))
            for m in re.finditer(r"\[\[([^\]]+)\]\]", raw):
                for part in m.group(1).split("|"):
                    if part.startswith("images/"):
                        self.images.append((n, part))
            line = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), raw)
            text = re.sub(r"(!?)\[((?:[^\]\\]|\\.)*)\]\(([^)]+)\)", r"\2", line)
            self.prose.append((n, text))
            h = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", raw)
            if h:
                a = anchor(h.group(2))
                k = seen.get(a, 0)
                seen[a] = k + 1
                self.anchors.add(a if k == 0 else f"{a}-{k}")
                continue
            # *italic* and ***bold italic***: the meter's own words
            for m in re.finditer(r"(?<![*\w])\*(?:\*\*)?(?!\*)([^*\n]+?)(?<!\*)\*(?:\*\*)?(?![*\w])", text):
                self.italics.append((n, m.group(1).strip()))


def anchor(heading):
    """A heading's anchor as GitHub makes it: lower case, punctuation gone, spaces as hyphens."""
    t = re.sub(r"`([^`]*)`", r"\1", heading)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("*", "").strip().lower()
    t = "".join(c for c in t if c.isalnum() or c in " -_")
    return t.replace(" ", "-")


def load_pages():
    pages = {}
    for f in sorted(os.listdir(HERE)):
        if f.endswith(".md"):
            with open(os.path.join(HERE, f), encoding="utf-8") as fh:
                pages[f[:-3]] = Page(f[:-3], fh.read())
    return pages


class Report:
    def __init__(self):
        self.found = 0

    def say(self, where, what):
        self.found += 1
        print(f"{where}: {what}")


def check_links(pages, repo, ref, rep):
    names = set(pages)
    folder = os.path.join(HERE, "images")
    pictures = set(os.listdir(folder)) if os.path.isdir(folder) else set()
    used = set()
    for p in pages.values():
        for n, src in p.images:
            if not src.startswith("images/"):
                rep.say(f"{p.name}:{n}", f"a picture outside images/: {src}")
                continue
            name = src[len("images/") :]
            used.add(name)
            if name not in pictures:
                rep.say(f"{p.name}:{n}", f"no such picture: {src}")
            elif not name.endswith(".png"):
                rep.say(f"{p.name}:{n}", f"pictures are PNG: {src}")
        for n, target in p.links:
            check_link(p, n, target, pages, names, repo, ref, rep)
    for name in sorted(pictures - used):
        rep.say(f"images/{name}", "no page shows this picture")
    if "_Sidebar" in pages:
        listed = {t.split("#")[0] for _, t in pages["_Sidebar"].links}
        for name in sorted(names - SPECIAL - listed):
            rep.say(name, "not in _Sidebar.md")
    else:
        rep.say("_Sidebar", "missing")
    if "Home" not in pages:
        rep.say("Home", "missing")


def check_link(p, n, target, pages, names, repo, ref, rep):
    where = f"{p.name}:{n}"
    if target.startswith("mailto:"):
        rep.say(where, "an e-mail link")
        return
    if target.startswith(REPO_URL + "/wiki/"):
        rep.say(where, f"a wiki page is linked by its name, not its URL: {target}")
        return
    m = re.match(re.escape(REPO_URL) + r"/(?:blob|tree)/([^/]+)/([^#?]+)(?:#(.+))?", target)
    if m:
        branch, path, frag = m.groups()
        if branch != "develop":
            rep.say(where, f"repo links go to develop: {target}")
        elif repo and git(repo, "cat-file", "-e", f"{ref}:{path}")[0] != 0:
            rep.say(where, f"not in the repo at {ref}: {path}")
        elif repo and frag and path.endswith(".md"):
            if frag not in Page(path, git(repo, "show", f"{ref}:{path}")[1]).anchors:
                rep.say(where, f"no such heading in the repo's {path}: #{frag}")
        return
    if re.match(r"^[a-z][a-z0-9+.-]*://", target):
        return  # an outside link: not fetched
    name, _, frag = target.partition("#")
    if name == "":
        name = p.name
    if name.startswith("images/"):
        return
    if name not in names:
        rep.say(where, f"no such page: {name}")
    elif frag and frag not in pages[name].anchors:
        rep.say(where, f"no such heading in {name}: #{frag}")


def check_rules(pages, rep):
    for p in pages.values():
        first = next((l for l in p.lines if l.strip()), "")
        if p.name not in SPECIAL and first.startswith("#"):
            rep.say(f"{p.name}:1", "a page starts with its summary: the title is the file's name")
        for n, text in p.prose:
            for pattern, why in RULES:
                m = re.search(pattern, text)
                if m:
                    rep.say(f"{p.name}:{n}", f"{why}: \"{m.group(0)}\"")
            raw = p.lines[n - 1]
            # (a table's row and a picture's line cannot wrap)
            if len(raw) > LINE_MAX and not raw.lstrip().startswith(("|", "![")):
                bare = re.sub(r"\]\([^)]*\)", "]()", raw)
                if len(bare) > LINE_MAX:
                    rep.say(f"{p.name}:{n}", f"a line of {len(raw)} characters (prose wraps at {LINE_MAX})")


def plain(text):
    """`text` with its `\\u{2019}` escapes read and its apostrophes straight, so a page may write either."""
    text = re.sub(r"\\u\{([0-9a-fA-F]+)\}", lambda m: chr(int(m.group(1), 16)), text)
    return text.replace("\u2019", "'")


def repo_texts(repo, ref):
    """Every string of the meter's sources at `ref`, one a line."""
    code, tar = git(repo, "archive", "--format=tar", ref, *TEXT_DIRS, binary=True)
    if code != 0:
        sys.exit(f"cannot read {ref} of {repo}")
    out = []
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        for member in t:
            if member.isfile() and member.name.endswith((".rs", ".slint")):
                src = t.extractfile(member).read().decode("utf-8", "replace")
                out.extend(m.group(1) for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"', src))
    return plain("\n".join(out))


def check_labels(pages, repo, ref, rep):
    texts = repo_texts(repo, ref)
    for p in pages.values():
        for n, phrase in ((n, plain(t)) for n, t in p.italics):
            for part in re.split(r"\s+→\s+", phrase):
                pieces = [part] if part in texts else re.split(r":\s+", part)
                for piece in pieces:
                    if piece and piece not in texts:
                        rep.say(f"{p.name}:{n}", f"italics are the meter's own words, and it has none like \"{piece}\"")


def check_docs_index(pages, repo, ref, rep):
    if "Engineering-notes" not in pages:
        return
    code, out = git(repo, "ls-tree", "-r", "--name-only", ref, "docs")
    listed = {t for _, t in pages["Engineering-notes"].links}
    for path in out.split():
        if path.endswith(".md") and f"{REPO_URL}/blob/develop/{path}" not in listed:
            rep.say("Engineering-notes", f"does not list {path}")


def sources():
    rows = {}
    path = os.path.join(HERE, "tools", "sources.tsv")
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            cols = line.split("\t")
            if len(cols) != 3:
                sys.exit(f"tools/sources.tsv:{n}: page, reviewed commit and sources, tab-separated")
            rows[cols[0]] = (cols[1], cols[2].split())
    return rows


def check_sources(pages, repo, ref, rep, stale):
    rows = sources()
    for name in sorted(set(pages) - SPECIAL - set(rows)):
        rep.say(name, "no row in tools/sources.tsv")
    for name in sorted(set(rows) - set(pages)):
        rep.say(f"tools/sources.tsv ({name})", "no such page")
    for name, (reviewed, paths) in sorted(rows.items()):
        for path in paths:
            if git(repo, "cat-file", "-e", f"{ref}:{path}")[0] != 0:
                rep.say(f"tools/sources.tsv ({name})", f"not in the repo at {ref}: {path}")
        if not stale:
            continue
        code, log = git(repo, "log", "--oneline", f"{reviewed}..{ref}", "--", *paths)
        if code != 0:
            rep.say(f"tools/sources.tsv ({name})", f"unknown commit {reviewed}")
        elif log.strip():
            print(f"{name}: its sources changed since {reviewed}:")
            for line in log.strip().split("\n"):
                print(f"    {line}")
            rep.found += 1


def check_shots(fresh, rep):
    ours = os.path.join(HERE, "images")
    made = {}
    for f in os.listdir(fresh):
        if f.startswith("wiki-") and f.endswith(".png"):
            made[f[len("wiki-") :]] = os.path.join(fresh, f)
    if not made:
        sys.exit(f"no wiki-*.png in {fresh}: run the repo's src/meter/tests/wiki.txt first")
    for name, path in sorted(made.items()):
        mine = os.path.join(ours, name)
        if not os.path.exists(mine):
            rep.say(f"images/{name}", "made by the script, not in the wiki")
        elif open(mine, "rb").read() != open(path, "rb").read():
            rep.say(f"images/{name}", "differs from the picture the script makes now")
    for name in sorted(set(os.listdir(ours)) - set(made)):
        if not name.startswith("web-"):  # (web-*.png: a browser's pictures, made by hand)
            rep.say(f"images/{name}", "no longer made by the script")


def check_scpi(address, rep):
    host, _, port = address.rpartition(":")
    path = os.path.join(HERE, "tools", "scpi-examples.tsv")
    with socket.create_connection((host, int(port)), timeout=5) as s:
        s.settimeout(10)
        f = s.makefile("rwb")
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                line = line.rstrip("\n")
                if not line or line.startswith("#"):
                    continue
                command, _, want = line.partition("\t")
                f.write(command.encode() + b"\n")
                f.flush()
                if "?" not in command:
                    continue
                answer = f.readline().decode("utf-8", "replace").strip()
                if not re.fullmatch(want, answer):
                    rep.say(f"tools/scpi-examples.tsv:{n}", f"{command} answered \"{answer}\", not {want}")


def main():
    ap = argparse.ArgumentParser(description="The wiki's checks.")
    ap.add_argument("--repo", help="the main repository's clone")
    ap.add_argument("--ref", default="upstream/develop", help="what the pages are checked against")
    ap.add_argument("--stale", action="store_true", help="list the pages whose sources changed since their review")
    ap.add_argument("--shots", metavar="DIR", help="compare images/ with the wiki-*.png in DIR")
    ap.add_argument("--scpi", metavar="HOST:PORT", help="run tools/scpi-examples.tsv against a meter or --serve")
    args = ap.parse_args()
    rep = Report()
    if args.scpi:
        check_scpi(args.scpi, rep)
    else:
        pages = load_pages()
        check_links(pages, args.repo, args.ref, rep)
        check_rules(pages, rep)
        if args.repo:
            check_labels(pages, args.repo, args.ref, rep)
            check_docs_index(pages, args.repo, args.ref, rep)
            check_sources(pages, args.repo, args.ref, rep, args.stale)
        else:
            print("(no --repo: repo links, on-screen names and sources not checked)")
        if args.shots:
            check_shots(args.shots, rep)
        print(f"{len(pages)} pages checked")
    if rep.found:
        print(f"{rep.found} found")
        sys.exit(1)
    print("clean")


if __name__ == "__main__":
    main()
