#!/usr/bin/env python3
"""Puts the page together: python3 build.py

Reads parts/, LICENSE and FONTS.txt, and writes index.html, rules/short.md and rules/full.md,
and the skill's own copies of the full rules and the license. Standard library only.
How a part is written: parts/README.md
"""
import html
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent
PARTS = ROOT / "parts"
ADDRESS = "https://arcade.line7.works/arcade/ux-laws"

HALVES = {"ui": "UI: does it look right?", "ux": "UX: does it make sense?"}

# What each kind of entry is made of: the lines at its top, then its sections. "?" means it can be left out.
KINDS = {
    "rule": (["kind", "status", "name", "line", "number?", "backing", "own colors?", "small text?"],
             ["broken: drawing", "broken: says", "broken: caption",
              "followed: drawing", "followed: says", "followed: caption",
              "why", "check it", "tell your ai", "in short?", "source", "style?", "symbols?"]),
    "law": (["kind", "name", "line", "own colors?"],
            ["broken: drawing", "broken: caption", "followed: drawing", "followed: caption",
             "when it matters", "broken when", "do this", "in short?", "source", "style?", "symbols?"]),
    "method": (["kind", "name", "line", "own colors?"],
               ["what it is", "drawing", "caption", "tips and tricks", "source", "style?", "symbols?"]),
}
BACKING = ("Standard", "Guideline", "Study", "Rule of thumb")
IN_A_DRAWING = set("div span p b i em br svg g path rect circle ellipse line polyline polygon text tspan use defs "
                   "clipPath mask pattern linearGradient stop".lower().split())
IN_WORDS = {"b", "a", "i"}
NEVER_CLOSED = {"br"}

# A few words under the link to a group. The UI half's names say enough without them.
ABOUT_GROUPS = {
    "What we notice": "Grouping, matching, standing out",
    "How we choose": "Menus, packages, fair defaults",
    "How we act": "Tapping, waiting, knowing it worked",
    "What we expect": "Familiar places and clear clues",
    "What we can hold in mind": "Codes, long lists, too much at once",
    "What keeps us going": "Progress, unfinished jobs, good endings",
    "How to find out": "Nine ways to ask and watch customers",
}
# Where a word too long for a narrow phone may split. Only on a closed row: never in what's copied or read out.
SPLITS = {"Connectedness": "Connected&shy;ness", "Discoverability": "Discover&shy;ability"}

# How wide each letter of the big number is, in ems, in Overpass at its heaviest.
WIDTHS = {**dict.fromkeys("0123456789", .64), "1": .5, ".": .3, ",": .3, " ": .22, "%": .92, "p": .62, "x": .6,
          "−": .62, "=": .62, "+": .62, "m": .93, "w": .85, "i": .3, "l": .3, "t": .42, "r": .44, "f": .4, "s": .54}


class Wrong(Exception):
    """Something in parts/ that has to be fixed before the page can be built."""


class Tags(HTMLParser):
    """Checks one piece of HTML: only the tags it may have, every one closed, nothing that runs."""

    def __init__(self, allowed):
        super().__init__(convert_charrefs=True)
        self.allowed, self.open, self.ids, self.css = allowed, [], [], ""

    def handle_starttag(self, tag, attrs):
        self.look(tag, attrs)
        if tag not in NEVER_CLOSED:
            self.open.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.look(tag, attrs)

    def look(self, tag, attrs):
        if tag not in self.allowed:
            raise Wrong("<%s> can't be used here" % tag)
        for name, value in attrs:  # however it's quoted, and with any character codes turned back into characters
            value = value or ""
            if name == "style" and "\\" in value:
                raise Wrong("a style= can't have \\ in it")
            if name not in ("href", "xlink:href", "class", "id"):  # every look it sets, as CSS, to check in one go
                self.css += value + ";\n" if name == "style" else "%s: %s;\n" % (name, value)
            if name.startswith("on"):
                raise Wrong("%s= would run a script" % name)
            if name == "id":
                self.ids.append(value)
            if name in ("href", "xlink:href") and tag != "a" and not value.startswith("#"):
                raise Wrong("%s=%r would load something. A drawing can only point at a #symbol" % (name, value))
            if name == "class" and re.search(r"(?:^|\s)g-", value):
                raise Wrong("the class %r is the page's own: names that start with g- are taken" % value)

    def handle_endtag(self, tag):
        if tag in NEVER_CLOSED:
            return
        if not self.open or self.open[-1] != tag:
            raise Wrong("</%s> doesn't close anything" % tag)
        self.open.pop()


def check(piece, allowed):
    tags = Tags(allowed)
    tags.feed(piece)
    tags.close()
    if tags.open:
        raise Wrong("<%s> is never closed" % tags.open[-1])
    return tags


def plain(piece):
    """The words of a piece, with no tags."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", piece)).split())


def markdown(piece):
    """The same words as Markdown: bold and links stay, everything else goes."""
    piece = re.sub(r'<a href="([^"]*)">(.*?)</a>', r"[\2](\1)", piece, flags=re.S)
    return plain(re.sub(r"</?b>", "**", piece))


# Reading a part

def read(path, half):
    """One part file as a dictionary, with everything it needs, or a loud complaint."""
    top, *rest = re.split(r"^== (.+?) ==$", path.read_text(encoding="utf-8"), flags=re.M)
    part = {}
    for line in filter(None, map(str.strip, top.splitlines())):
        key, colon, value = line.partition(": ")
        if not colon or key in part:
            raise Wrong("%r at the top isn't a new 'word: value' line" % line)
        part[key] = value.strip()
    for name, body in zip(rest[::2], rest[1::2]):
        if name in part:
            raise Wrong("there are two of == %s ==" % name)
        part[name] = body.strip("\n")
    kind = part.get("kind")
    if kind not in (("rule",) if half == "ui" else ("law", "method")):
        raise Wrong("its kind can't be %r" % kind)
    part.update(slug=path.stem, half=half, done=part.get("status", "done") == "done")
    if part.get("status", "done") not in ("done", "to do"):
        raise Wrong("its status is 'to do' or 'done', not %r" % part["status"])
    needed = [k for keys in KINDS[kind] for k in keys]
    known = {k.rstrip("?") for k in needed} | {"slug", "half", "done"}
    if set(part) - known:
        raise Wrong("nothing uses %s" % ", ".join(sorted(set(part) - known)))
    if not part["done"]:  # only its top lines and where its source is
        needed = [k for k in needed if k in KINDS[kind][0]]
    missing = [k for k in needed if not k.endswith("?") and not part.get(k, "").strip()]
    if missing:
        raise Wrong("it has no %s" % ", no ".join(missing))
    look_over(part)
    return part


def look_over(part):
    """The rules a part can break without looking broken. For honest mistakes, not for someone trying to get past it."""
    check(part["name"], set())
    check(part["line"], IN_WORDS)
    if part["kind"] == "rule":
        if part["backing"] not in BACKING:
            raise Wrong("backing is one of %s" % ", ".join(BACKING))
        if part.get("number"):
            if part["number"].count("|") > 1:
                raise Wrong("number can have one | at most, where the center line cuts it, like 16|px")
            if number(part) not in " ".join(map(plain, re.findall(r"<b>(.*?)</b>", part["line"]))):
                raise Wrong("its number, %s, isn't in bold in its line" % number(part))
    looks = part.get("style", "") + "\n"
    for name, piece in part.items():
        if name in ("slug", "half", "done", "style") or name in KINDS[part["kind"]][0]:
            continue
        try:
            drawn = name.endswith("drawing") or name == "symbols"
            tags = check(piece, IN_A_DRAWING | {"symbol"} if drawn else set() if name.endswith("says") else IN_WORDS)
        except Wrong as wrong:
            raise Wrong("in == %s ==, %s" % (name, wrong)) from None
        looks += tags.css
        for i in tags.ids:
            if name != "symbols":
                raise Wrong("an id in == %s ==. Ids only go in == symbols ==" % name)
            if not i.startswith(part["slug"] + "-"):
                raise Wrong("the id %r has to start with %s-" % (i, part["slug"]))
    if "source" in part:
        links = re.findall(r'<a href="(https://[^"]+)">[^<]+</a>', part["source"])
        if not links or len(links) != part["source"].count("<a"):
            raise Wrong('its source needs a link like <a href="https://...">Words</a>')
        if not re.match(r"[^<]*\S", part["source"]) or plain(part["source"].split("</a>")[-1]):
            raise Wrong("its source is words first, then the link or links, and nothing after")
    if "tips and tricks" in part:
        for tip in tips(part):
            if not re.match(r"<b>[^<]*\w[^<]*</b> *\S", tip):
                raise Wrong("in == tips and tricks ==, this isn't <b>Title</b> and then the tip: %r" % tip[:60])
    closed_in(part.get("style", ""))
    if re.search(r"url\(|image-set\(|src\(|@import", looks, flags=re.I):
        raise Wrong("a drawing can't load anything")
    colors = re.findall(r"#(?:[0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{3,4})\b(?!-)|\b(?:rgb|hsl|oklch|oklab|lab|lch)a?\("
                        r"|(?:fill|stroke|color|background):\s*(?:white|black|red|green|blue|yellow|gr[ae]y)\b",
                        looks, flags=re.I)
    if colors and "own colors" not in part:
        raise Wrong("%s is a written-in color. Use a token, or say why at the top with 'own colors: ...'" % colors[0])
    for size in text_sizes(looks):
        if size < 12 and "small text" not in part:
            raise Wrong("text at %gpx. Nothing under 12, unless that's the lesson: 'small text: ...'" % size)


def closed_in(style):
    """A part's styles go inside a rule of their own, so no bracket may close one it didn't open."""
    if "\\" in style or "</" in style:
        raise Wrong("== style == can't have \\ or </ in it")
    bare = re.sub(r"/\*.*?\*/", "", style, flags=re.S)
    bare = re.sub(r"\"[^\"\n{}]*\"|'[^'\n{}]*'", "", bare)
    if re.search(r"/\*|[\"']", bare):
        raise Wrong("== style == has a comment or a quote that's never closed, or a bracket inside quotes")
    deep = 0
    for bracket in re.findall(r"[{}]", bare):
        deep += 1 if bracket == "{" else -1
        if deep < 0:
            break
    if deep:
        raise Wrong("the brackets in == style == don't match")


def text_sizes(looks):
    """Every text size a drawing sets, in px."""
    looks = re.sub(r"/\*.*?\*/|\s*!important", "", looks, flags=re.S | re.I)
    found = re.findall(r"font-size\s*:\s*([^;}]+)", looks, flags=re.I)
    for font in re.findall(r"(?<![\w-])font\s*:\s*([^;}]+)", looks, flags=re.I):
        font = re.sub(r"\s*/\s*", "/", font.strip())
        size = re.search(r"(?<![/\w.])[\d.]+(?:px|rem)\b", font, flags=re.I)  # what comes after a / is line spacing
        if font != "inherit":
            found.append(size.group() if size else font)
    for size in map(str.strip, found):
        plainly = re.match(r"(\d+\.?\d*|\.\d+)(px|rem|)$", size, flags=re.I)
        if not plainly:
            raise Wrong("a text size of %r. Write it in px, so it can be checked" % size)
        yield float(plainly.group(1)) * (16 if plainly.group(2).lower() == "rem" else 1)


def tips(part):
    return [line.strip() for line in part["tips and tricks"].splitlines() if line.strip()]


def number(part):
    return part["number"].replace("|", "")


def scoped(part):
    """A part's own styles, so they only reach its own drawings."""
    style, frames = part.get("style", ""), []

    def lift(match):  # @keyframes can't sit inside another rule, so it goes outside, under a name of its own
        if not match.group(1).startswith(part["slug"] + "-"):
            raise Wrong("@keyframes %s has to start with %s-" % (match.group(1), part["slug"]))
        frames.append(match.group(0))
        return ""
    style = re.sub(r"@keyframes ([\w-]+) \{(?:[^{}]|\{[^{}]*\})*\}", lift, style)
    if "@keyframes" in style:
        raise Wrong("write @keyframes as '@keyframes %s-name { from { ... } to { ... } }'" % part["slug"])
    style = "\n".join(line.rstrip() for line in style.splitlines() if line.strip())
    return "\n".join((["#%s .g-draw {\n%s\n}" % (part["slug"], style)] if style else []) + frames)


# The page

def icon(name):
    return '<svg class="g-i" aria-hidden="true"><use href="#g-%s"/></svg>' % name


def copy_button(what, label, cls="g-btn"):
    return ('<button type="button" class="%s" data-copy="%s"><span data-label>%s</span>'
            '<span class="g-sheets">%s</span><span class="g-done">%s</span></button>'
            % (cls, what, label, icon("copy"), icon("tick")))


def drawing(part, name):
    kit, says = "g-true" if part["kind"] == "rule" else "g-zoom", part.get(name.replace("drawing", "says"))
    # A UI drawing is described. An older one is left out, because its caption already says it.
    told = 'role="img" aria-label="%s"' % html.escape(plain(says)) if says else 'aria-hidden="true"'
    return '<div class="g-frame"><div class="g-draw %s" %s>\n%s\n</div></div>' % (kit, told, part[name])


def note(title, words):
    return "<div><h5>%s</h5><p>%s</p></div>" % (title, words)


def pair(part):
    def shot(side, name, title, mark):
        return ('<figure class="g-shot %s">\n<p class="g-mark">%s%s</p>\n%s\n<figcaption>%s</figcaption>\n</figure>'
                % (side, icon(mark), title, drawing(part, name + ": drawing"), part[name + ": caption"]))
    return '<div class="g-pair g-two">\n%s\n%s\n</div>' % (
        shot("g-l", "broken", "Broken", "cross"), shot("g-r", "followed", "Followed", "tick"))


def big(part):
    """The number, huge, cut by the center line. It's as big as its longer side lets it be."""
    if not part.get("number"):
        return ""
    sides = part["number"].split("|")
    widest = max(sum(WIDTHS.get(c, .62) for c in side) for side in sides)
    if len(sides) == 1:  # it sits on the line, and changes color where it crosses
        return ('\n<p class="g-big g-cut" aria-hidden="true" style="--wide:%.2f">%s</p>'
                % (widest / 2, sides[0].replace(" ", "&nbsp;")))
    return ('\n<p class="g-big g-two" aria-hidden="true" style="--wide:%.2f"><span class="g-l">%s</span>'
            '<span class="g-r">%s</span></p>' % (widest, *(s.replace(" ", "&nbsp;") for s in sides)))


def source(part):
    words, links = re.match(r"([^<]*)(.*)", part["source"], re.S).groups()
    label = "<b>%s.</b> " % part["backing"] if "backing" in part else ""
    links = "".join("<p>%s</p>" % a for a in re.findall(r"<a .*?</a>", links, re.S))
    back = '<p class="g-back"><a href="#%s">Back to the top of %s</a></p>' % (part["slug"], part["name"])
    return ('<div class="g-src g-two"><div class="g-l"><p>%s%s</p></div><div class="g-r">%s%s</div></div>'
            % (label, words.strip(), links, back))


def inside(part):
    """What shows when a row is open."""
    kind, slug = part["kind"], part["slug"]
    if not part["done"]:
        return ('<p class="g-soon g-two"><span class="g-l">Not drawn yet. </span>'
                '<span class="g-r">What to aim for is in the line above.</span></p>')
    if kind == "method":
        listed = "\n".join("<li>%s</li>" % tip for tip in tips(part))
        return """<div class="g-notes g-how g-two g-turn">
<div class="g-l">%s
<figure>%s
<figcaption>%s</figcaption></figure></div>
<div class="g-r"><h5>Tips and tricks</h5>
<ul role="list">
%s
</ul>
%s</div>
</div>
%s""" % (note("What it is", part["what it is"]), drawing(part, "drawing"), part["caption"], listed,
         copy_button("lead-method " + slug, "Copy this method"), source(part))
    left = ("Why", "Check it") if kind == "rule" else ("When it matters", "Broken when")
    right = "Tell your AI" if kind == "rule" else "Do this"
    return """%s%s
<div class="g-notes g-two g-turn">
<div class="g-l">%s</div>
<div class="g-r">%s
%s</div>
</div>
%s""" % (pair(part), big(part), "\n".join(note(t, part[t.lower()]) for t in left),
         note(right, part[right.lower()]), copy_button("lead-%s %s" % (kind, slug), "Copy this " + kind), source(part))


# What stays in one piece on a closed row wherever it fits on a line, with the full stop after it
WHOLE = r"(?:<b>.*?</b>|\d[\d.]* to \d[\d.]*|\d[\d.]* (?:milliseconds|seconds|characters))[^\s<]*"


def row(part):
    line = re.sub(WHOLE, r'<span class="g-keep">\g<0></span>', part["line"])
    name = part["name"]
    for word, split in SPLITS.items():
        name = name.replace(word, split)
    # A screen reader gets the name without the hidden break, from the heading and from the row it opens
    told = "" if name == part["name"] else ' aria-label="%d %s"' % (part["n"], part["name"])
    return """<details class="g-rule g-edge" id="%s">
<summary class="g-two"><h4 class="g-l"%s><b>%d</b> <span>%s</span></h4> <span class="g-r"><span class="g-say">%s</span> <span class="g-tog"><span class="g-shut">Open</span><span class="g-open">Close</span><i class="g-plus" aria-hidden="true"></i></span></span></summary>
%s
</details>""" % (part["slug"], told, part["n"], name, line, inside(part))


def half(name, groups):
    """One half of the page: its heading, its copy button, the links to its groups, then the groups."""
    entries = [part for _, _, parts in groups for part in parts]
    first, second = HALVES[name].split(" it ")
    links = ['<li><a href="#%s"><span>%s</span> <small>%d to %d</small>%s</a></li>'
             % (gid, title, parts[0]["n"], parts[-1]["n"],
                ' <small class="g-about">%s</small>' % ABOUT_GROUPS[title] if title in ABOUT_GROUPS else "")
             for title, gid, parts in groups]
    middle = (len(links) + 1) // 2
    if name == "ui":
        count = "%d rules." % len(entries)
    else:
        laws = sum(part["kind"] == "law" for part in entries)
        count = "%d laws and %d methods." % (laws, len(entries) - laws)
    count += " Yellow marks the spot in every drawing. A dashed yellow box means something’s missing."
    if name == "ui":
        count += " “px” is short for pixel, the unit screens are measured in."
    out = ["""<section class="g-half g-edge" id="%(id)s" aria-labelledby="%(id)s-h">
<h2 id="%(id)s-h" class="g-cut"><span>%(first)s it </span><span>%(second)s</span></h2>
<div class="g-note g-two"><div class="g-l"><p>%(count)s</p></div><div class="g-r g-js">%(button)s</div></div>
<nav class="g-jump g-two g-edge" aria-label="%(short)s groups"><ul class="g-l" role="list">%(left)s</ul><ul class="g-r" role="list">%(right)s</ul></nav>
""" % dict(id=name, first=first, second=second, count=count, short=name.upper(),
           button=copy_button("short-lead short-" + name, "Copy only " + name.upper()),
           left="".join(links[:middle]), right="".join(links[middle:]))]
    for title, gid, parts in groups:
        out.append('<section class="g-group" id="%s" aria-labelledby="%s-h">\n<h3 class="g-cut" id="%s-h">%s</h3>\n%s\n'
                   '<div class="g-last g-edge"></div>\n</section>\n'
                   % (gid, gid, gid, title, "\n".join(map(row, parts))))
    return "\n".join(out) + "</section>"


# The text people copy. Each piece is (its name for a copy button, or None, and its Markdown), in order.
# A button names one piece, or two to copy one after the other: a line that says what it is, then the text.

ONE = {  # what the button in a row puts before its entry, so the text makes sense on its own
    "rule": "One rule from A field guide to UI & UX. Follow it when you design, build or review a screen. "
            "The whole guide is at %s\n\n" % ADDRESS,
    "law": "One law from A field guide to UI & UX. Follow it when you design, build or review a screen. "
           "The whole guide is at %s\n\n" % ADDRESS,
    "method": "One method from A field guide to UI & UX. Use it to find out what customers need. "
              "The whole guide is at %s\n\n" % ADDRESS,
}

def what_to_do(part):
    return plain(part.get("tell your ai") or part.get("do this") or part["line"])


def in_short(part):
    return "- **%s:** %s\n" % (html.unescape(part["name"]), plain(part.get("in short", "")) or what_to_do(part))


def short(halves):
    pieces = [("short-lead", "# A field guide to UI & UX: the short version\n\n"
                     "Follow these when you design, build or review a screen. "
                     "The full guide, with the reasons and drawings, is at %s\n" % ADDRESS)]
    for name, groups in halves.items():
        lines = [in_short(part) for _, _, parts in groups for part in parts
                 if part["kind"] != "method"]  # methods are research, not rules for a screen
        pieces.append(("short-" + name, "\n## %s\n\n%s" % (HALVES[name], "".join(lines))))
    return pieces


def full(halves):
    pieces = [(None, "# A field guide to UI & UX\n\nEvery rule, law and method, with the reasons. "
                     "Follow them when you design, build or review a screen. The drawings are at %s\n" % ADDRESS)]
    for name, groups in halves.items():
        pieces.append((None, "\n## %s\n" % HALVES[name]))
        for title, _, parts in groups:
            pieces.append((None, "\n### %s\n" % title))
            pieces += [p for part in parts for p in ((None, "\n"), (part["slug"], entry_text(part)))]
    return pieces


def heading(part):
    """Its half, its number on the page and its name: UI 21. Buttons a thumb can hit. The /ux-check skill reads these."""
    return "%s %d. %s" % ("UI" if part["kind"] == "rule" else "UX", part["n"], html.unescape(part["name"]))


def entry_text(part):
    lines = ["#### %s" % heading(part), "", plain(part["line"]), ""]
    if part["done"]:
        if part["kind"] == "method":
            lines.append("- What it is: " + plain(part["what it is"]))
            for tip in tips(part):
                title, words = re.match(r"<b>(.*?)</b>(.+)", tip).groups()
                lines.append("- %s: %s" % (plain(title), plain(words)))
        else:
            names = {"rule": ("Why", "Check it"), "law": ("When it matters", "Broken when")}
            lines += ["- %s: %s" % (n, plain(part[n.lower()])) for n in names[part["kind"]]]
            lines.append("- Do this: " + what_to_do(part))
        backing = part["backing"] + ". " if "backing" in part else ""
        lines.append("- Source: " + backing + markdown(part["source"]))
    else:
        lines.pop()
    return "\n".join(lines) + "\n"


def text_of(pieces):
    return "".join(body for _, body in pieces)


def copyable(pieces):
    """The same text for the page, with each piece a button copies in a span of its own."""
    out = ""
    for name, body in pieces:
        body = html.escape(body, quote=False)
        out += '<span data-text="%s">%s</span>' % (name, body) if name else body
    return out


def about(path, work, *given):
    """Does one job on one part. Whatever goes wrong, the message starts with the part's name."""
    try:
        return work(*given)
    except Wrong as wrong:
        raise Wrong("%s: %s" % (path, wrong)) from None
    except Exception as problem:  # a mistake nobody thought of: still say where it is
        raise Wrong("%s: something in it can't be read (%s: %s)" % (path, type(problem).__name__, problem)) from problem


def load():
    """Every part, in the order parts/order.txt gives: {half: [(group, id, [part, ...]), ...]}"""
    halves, where, groups, seen, wrong = {}, None, None, set(), []
    for line in (PARTS / "order.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("## "):
            title, _, gid = line[3:].partition(" #")
            if not gid:
                raise Wrong("order.txt: %r needs an address, like ## Text #text" % line)
            groups.append((title, gid, []))
        elif line.startswith("# "):
            where, groups = line[2:], []
            if where not in HALVES:
                raise Wrong("order.txt: %r is neither ui nor ux" % where)
            halves[where], n = groups, 0
        elif line:
            if not groups:
                raise Wrong("order.txt: %r comes before any group" % line)
            path = PARTS / where / (line + ".html")
            n += 1
            try:
                if path in seen or not path.exists():
                    raise Wrong("%s: it's in order.txt%s" % (
                        path.relative_to(ROOT), " twice" if path in seen else ", but there's no such file"))
                seen.add(path)
                groups[-1][2].append(dict(about(path.relative_to(ROOT), read, path, where), n=n))
            except Wrong as problem:
                wrong.append(str(problem))
    if list(halves) != list(HALVES):
        raise Wrong("order.txt: it needs # ui, then # ux")
    wrong += ["%s: it isn't in order.txt" % p.relative_to(ROOT)
              for name in HALVES for p in sorted((PARTS / name).iterdir())
              if p not in seen and not p.name.startswith(".")]
    if wrong:
        raise Wrong("\n".join(wrong))
    return halves


def outputs():
    """Every file this makes: {path from the repo's root: its text}"""
    halves = load()
    parts = [part for groups in halves.values() for _, _, group in groups for part in group]
    page = {p.name: p.read_text(encoding="utf-8").strip("\n") for p in (PARTS / "page").iterdir()
            if not p.name.startswith(".")}
    styles = []
    for part in parts:  # every job once, on its own, so a mistake shows up with the name of its part
        path = "parts/%s/%s.html" % (part["half"], part["slug"])
        for job in (row, entry_text, in_short):
            about(path, job, part)
        styles.append(about(path, scoped, part))
    fill = {
        "fonts": page["fonts.css"], "page style": page["page.css"], "drawing style": page["drawings.css"],
        "own styles": "\n".join(filter(None, styles)),
        "icons": page["icons.html"], "own symbols": "\n".join(p["symbols"] for p in parts if p.get("symbols")),
        # The page travels without the repo, so both licenses go inside it
        "license": (ROOT / "LICENSE").read_text(encoding="utf-8").strip(),
        "font license": (ROOT / "FONTS.txt").read_text(encoding="utf-8").strip(),
        "copy script": page["copy.js"], "color script": page["colors.js"],
        "copy button": copy_button("short", "Copy the rules", "g-btn g-main"),
        "short text": copyable(short(halves)), "full text": copyable(full(halves)),
        "lead text": copyable([("lead-" + kind, words) for kind, words in ONE.items()]),
        **{name: half(name, groups) for name, groups in halves.items()},
    }
    left = set(fill)

    def put(match):
        left.discard(match.group(1))
        return fill[match.group(1)]
    index = re.sub(r"\{\{([\w ]+)\}\}", put, page["page.html"]) + "\n"
    if left:
        raise Wrong("parts/page/page.html has no place for %s" % ", ".join(sorted(left)))
    return {"index.html": index, "rules/short.md": text_of(short(halves)), "rules/full.md": text_of(full(halves)),
            "skills/ux-check/guide.md": text_of(full(halves)), "skills/ux-check/LICENSE": (ROOT / "LICENSE").read_text(encoding="utf-8")}


def main():
    try:
        made = outputs()
    except Wrong as wrong:
        sys.exit("Not built.\n%s" % wrong)
    for name, text in made.items():
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        print("%s: %d KB" % (name, len(text.encode("utf-8")) // 1000))
    waiting = [p["slug"] for groups in load().values() for _, _, ps in groups for p in ps if not p["done"]]
    if waiting:
        print("%d still to do: %s" % (len(waiting), ", ".join(waiting)))


if __name__ == "__main__":
    main()
