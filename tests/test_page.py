"""What has to stay true of the page. Standard library only: python3 -m unittest discover -s tests -v"""
import cmath
import html
import itertools
import math
import pathlib
import re
import sys
import tempfile
import unicodedata
import unittest
import unittest.mock
from collections import Counter
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

WCAG = "https://www.w3.org/WAI/WCAG22/Understanding/%s.html"
USWDS = "https://designsystem.digital.gov/components/typography/"
APPLE = "https://developer.apple.com/design/human-interface-guidelines/%s"
GOVUK = "https://design-system.service.gov.uk/components/%s/"
HOBDAY = "https://anthonyhobday.com/sideprojects/saferules/"

# The UI half in page order, by group: each name -> its number, or None, and the pages it may link to.
# Each page was opened and read before it went in the list.
UI_GROUPS = {
    "Text": {
        "Text big enough to read": ("16px", [USWDS]),
        "Text that stands out": ("4.5 to 1", [WCAG % "contrast-minimum"]),
        "Lines that aren’t too wide": ("66", [USWDS, WCAG % "visual-presentation"]),
        "Paragraphs that start at the same edge": (None, [USWDS]),
        "Loose paragraphs, tight headlines": ("1.5", [USWDS]),
        "Prices that line up": (None, [
            GOVUK % "table", "https://m2.material.io/design/typography/understanding-typography.html"]),
        "Two fonts at most": ("2", [HOBDAY]),
    },
    "Color": {
        "Color is never the only clue": (None, [
            WCAG % "use-of-color",
            "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness"]),
        "One color, one job": (None, [APPLE % "color"]),
        "Words you can read on any photo": ("54%", [
            WCAG % "contrast-minimum", "https://www.nngroup.com/articles/text-over-images/"]),
        "No gray text on a colored background": (None, ["https://m2.material.io/design/color/text-legibility.html"]),
    },
    "Space": {
        "The main thing shows first": (None, ["https://www.nngroup.com/articles/visual-hierarchy-ux-definition/"]),
        "More space between groups than inside them": ("double", [
            "https://www.nngroup.com/articles/form-design-white-space/"]),
        "Gaps from one short list": ("8", [
            "https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units"]),
        "Everything lines up with something": (None, [APPLE % "layout"]),
        "No box inside a box": (None, [
            "https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4"]),
    },
    "Pictures and shapes": {
        "Photos cropped, never stretched": ("2px", [
            "https://developer.chrome.com/docs/lighthouse/best-practices/image-aspect-ratio",
            "https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/image-aspect-ratio.js"]),
        "Smaller corners inside bigger ones": ("30 − 20 = 10", [HOBDAY]),
        "One icon family": (None, [APPLE % "icons"]),
    },
    "Buttons and forms": {
        "One main button": ("One", [GOVUK % "button", APPLE % "buttons"]),
        "Buttons a thumb can hit": ("44px", [APPLE % "buttons", WCAG % "target-size-minimum"]),
        "Labels that stay put": (None, [GOVUK % "text-input"]),
        "A word with every icon": ("88%", [
            "https://web.archive.org/web/2023/https://www.usertesting.com/blog/user-friendly-ui-icons",
            "https://www.nngroup.com/articles/icon-usability/"]),
    },
    "Phones and movement": {
        "Nothing scrolls sideways": ("320px", [WCAG % "reflow"]),
        "Nothing jumps while it loads": ("0.1", ["https://web.dev/articles/cls"]),
        "Movement that’s quick": ("0.1 and 0.4", [
            "https://www.nngroup.com/articles/animation-duration/",
            "https://m1.material.io/motion/duration-easing.html"]),
    },
}
RULES = {name: about for group in UI_GROUPS.values() for name, about in group.items()}

LAWS_OF_UX = "https://lawsofux.com/%s/"
NNGROUP = "https://www.nngroup.com/articles/%s/"

# The UX half in page order, by group: each name -> the page it links to. The numbers follow from the order.
# A law with a page on lawsofux.com has that page's name here. A law without one has its own whole address.
LAW_GROUPS = {
    "What we notice": {
        "Law of Proximity": "law-of-proximity",
        "Law of Common Region": "law-of-common-region",
        "Law of Similarity": "law-of-similarity",
        "Law of Uniform Connectedness": "law-of-uniform-connectedness",
        "Law of Prägnanz": "law-of-pr%C3%A4gnanz",
        "Law of Closure": NNGROUP % "principle-closure",
        "Law of Continuity": "https://psychclassics.yorku.ca/Wertheimer/Forms/forms.htm",
        "Von Restorff Effect": "von-restorff-effect",
        "Selective Attention": "selective-attention",
        "Stroop Effect": "https://psychclassics.yorku.ca/Stroop/",
        "Aesthetic-Usability Effect": "aesthetic-usability-effect",
    },
    "How we choose": {
        "Hick’s Law": "hicks-law",
        "Choice Overload": "choice-overload",
        "Analysis Paralysis": "https://health.clevelandclinic.org/analysis-paralysis",
        "Principle of Least Effort": "https://en.wikipedia.org/wiki/Principle_of_least_effort",
        "Cognitive Bias": "cognitive-bias",
        "Occam’s Razor": "occams-razor",
        "Pareto Principle": "pareto-principle",
        "Campbell’s Law": "https://en.wikipedia.org/wiki/Campbell%27s_law",
    },
    "How we act": {
        "Fitts’s Law": "fittss-law",
        "Accot-Zhai Steering Law": NNGROUP % "steering-law",
        "Simon Effect": "https://www.psytoolkit.org/experiment-library/simon.html",
        "Doherty Threshold": "doherty-threshold",
        "Feedback": NNGROUP % "visibility-system-status",
        "Postel’s Law": "postels-law",
        "Constraints": NNGROUP % "slips",
        "Parkinson’s Law": "parkinsons-law",
        "Flow": "flow",
    },
    "What we expect": {
        "Jakob’s Law": "jakobs-law",
        "Mental Model": "mental-model",
        "Conceptual Model": "https://jnd.org/design-as-communication/",
        "Affordances": "https://jnd.org/affordances-and-design/",
        "Signifiers": "https://jnd.org/signifiers-not-affordances/",
        "Discoverability": NNGROUP % "navigation-ia-tests",
        "Mapping": NNGROUP % "natural-mappings",
        "Cognitive Dissonance": "https://www.simplypsychology.org/cognitive-dissonance.html",
        "Paradox of the Active User": "paradox-of-the-active-user",
        "Tesler’s Law": "teslers-law",
    },
    "What we can hold in mind": {
        "Cognitive Load": "cognitive-load",
        "Working Memory": "working-memory",
        "Short-Term Memory": "https://www.simplypsychology.org/peterson-peterson.html",
        "Miller’s Law": "millers-law",
        "Chunking": "chunking",
        "Serial Position Effect": "serial-position-effect",
    },
    "What keeps us going": {
        "Goal-Gradient Effect": "goal-gradient-effect",
        "Zeigarnik Effect": "zeigarnik-effect",
        "Peak-End Rule": "peak-end-rule",
    },
}
METHOD_GROUPS = {
    "How to find out": {
        "User Interview": "user-interviews",
        "Contextual Inquiry": "contextual-inquiry",
        "UX Survey": "qualitative-surveys",
        "User Personas": "persona",
        "Affinity Mapping": "affinity-diagram",
        "Journey Mapping": "journey-mapping-101",
        "Card Sorting": "card-sorting-definition",
        "Design Principles": "design-principles",
        "Usability Test": "usability-testing-101",
    },
}
LAWS = {name: page if page.startswith("https://") else LAWS_OF_UX % page
        for group in LAW_GROUPS.values() for name, page in group.items()}
METHODS = {name: NNGROUP % slug for group in METHOD_GROUPS.values() for name, slug in group.items()}

MAX_BYTES = 660_000  # room for 82 finished entries and the two fonts

# The few words under each link to a group in the UX half
ABOUT_GROUPS = ["Grouping, matching, standing out", "Menus, packages, fair defaults", "Tapping, waiting, knowing it worked",
                "Familiar places and clear clues", "Codes, long lists, too much at once",
                "Progress, unfinished jobs, good endings", "Nine ways to ask and watch customers"]
HIDDEN_BREAK = "\u00ad"

LOADS = {"src", "srcset", "poster", "data", "background"}


VOID = {"meta", "link", "br", "img", "input", "hr", "source", "wbr"}

# The classes that put yellow on the spot: parts/README.md, "Marking the spot"
MARKS = {"spot", "y", "hl", "sq", "miss", "band"}

# What makes a mark in a drawing, and what each needs before it shows.
SHAPES = {"path": "d", "circle": "r", "ellipse": "rx", "rect": "width", "use": "href"}


class Node:
    """One element: its tag, classes, attributes, and what's inside it (elements and text)."""

    def __init__(self, tag, attrs=(), parent=None):
        self.tag, self.attrs, self.parent, self.inside = tag, dict(attrs), parent, []
        self.classes = (self.attrs.get("class") or "").split()

    def text(self):
        return "".join(i if isinstance(i, str) else i.text() for i in self.inside)

    def words(self):
        return " ".join(self.text().split())

    def is_a(self, selector):
        tag, _, cls = selector.partition(".")
        return tag in ("", self.tag) and (not cls or cls in self.classes)

    def kids(self, selector=""):
        return [i for i in self.inside if isinstance(i, Node) and i.is_a(selector)]

    def all(self, selector=""):
        """Every match below this one. "div.why p" is a p anywhere inside a div.why."""
        first, _, rest = selector.partition(" ")
        found = [n for kid in self.kids() for n in ([kid] if kid.is_a(first) else []) + kid.all(first)]
        return [n for f in found for n in f.all(rest)] if rest else found

    def marks(self):
        """How many shapes and words a drawing has, leaving out any that wouldn't show."""
        shapes = sum(bool(n.attrs.get(SHAPES[n.tag])) for n in self.all() if n.tag in SHAPES)
        return shapes + sum(isinstance(i, str) and bool(i.strip()) for n in [self] + self.all() for i in n.inside)


class Page(HTMLParser):
    """The page as a tree, and the lines with anything that would run or load."""

    def __init__(self):
        super().__init__()
        self.runs, self.loads = [], []
        self.root = self.open = Node("root")

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.open)
        if tag == "script" or any(name.startswith("on") for name in node.attrs):
            self.runs.append(self.getpos()[0])
        for name, value in node.attrs.items():
            value = value or ""
            outside = name in LOADS or (name in ("href", "xlink:href") and tag not in ("a", "area"))
            if outside and not value.startswith(("#", "data:")):
                self.loads.append((self.getpos()[0], value[:80]))
        self.open.inside.append(node)
        if tag not in VOID:
            self.open = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        node = self.open
        while node is not None and node.tag != tag:
            node = node.parent
        if node is not None and node.parent is not None:
            self.open = node.parent

    def handle_data(self, data):
        self.open.inside.append(data)


def name_of(entry):
    return " ".join(h.words() for h in entry.all("h4 span")).replace(HIDDEN_BREAK, "")


def shown(node):
    """Each link in a node: where it goes."""
    return [a.attrs.get("href") for a in node.all("a")]


# Reading the yellow in a drawing. What these can't read is a failure that says so, never a pass.

def cant_read(what):
    raise AssertionError("this test can't read %s. Draw it more simply, or teach the test" % what)


def tidy(css):
    return re.sub(r"\s", "", css or "").lower()


def rules_in(style):
    """Each rule in a style: its selector, what it sets with no spaces, and whether it's inside another rule."""
    style = re.sub(r"/\*.*?\*/", "", style, flags=re.S)
    for rule in re.finditer(r"([^{};]+)\{([^{}]*)\}", style):
        before = style[:rule.start()]
        yield rule.group(1).strip(), tidy(rule.group(2)), before.count("{") > before.count("}")


def around(node):
    """Everything a node is inside, from the nearest out."""
    while node.parent:
        node = node.parent
        yield node


def matches(node, selector):
    """Whether a selector made of classes and tags, such as .lb.on, .holes span or .cmp > *, reaches a node."""
    steps = re.split(r"\s*>\s*|\s+", selector)
    for n, step in enumerate(steps):
        if not re.fullmatch(r"(\.[\w-]+)+" if n == 0 else r"[a-z]*(\.[\w-]+)*|\*", step):
            cant_read("a color on %r" % selector)

    def fits(node, step):
        tag, *classes = step.split(".")
        return tag in ("", "*", node.tag) and set(classes) <= set(node.classes)
    *outer, last = steps
    outside = around(node)
    return fits(node, last) and all(any(fits(n, step) for n in outside) for step in reversed(outer))


def fill(node):
    """An SVG element's color, by its token's name: its own, or what it's inside. The later a class is in drawings.css, the more
    it counts."""
    by_class = {"mu": "mute", "lt": "screen", "e": "none", "s": "none", "q": "soft", **dict.fromkeys(MARKS, "yellow"), "w": "screen"}
    for node in itertools.takewhile(lambda n: n.tag not in ("root", "div", "span", "p", "b", "i", "em"), [node, *around(node)]):
        own = re.search(r"(?<![\w-])fill:([^;]+)", tidy(node.attrs.get("style")))
        found = own and own.group(1) or next((by_class[c] for c in by_class if c in node.classes), None) or tidy(node.attrs.get("fill"))
        if found:
            return re.sub(r"var\(--([\w-]+)\)", r"\1", found)
    return "ink"


def numbers(text, *how_many):
    found = re.findall(r"-?(?:\d+\.?\d*|\.\d+)", text)
    if re.sub(r"[\s,]", "", text) != "".join(found) or len(found) not in how_many:
        cant_read("the numbers in %r" % text)
    return [float(n) for n in found]


def pieces(shape):
    """The corners of each separate piece of a yellow shape. A spot is one complex number: across, then down."""
    def at(*names):
        return complex(*(numbers(shape.attrs.get(name, "0"), 1)[0] for name in names))
    if shape.tag == "rect":
        return [[at("x", "y"), at("x", "y") + at("width", "height")]]
    if shape.tag == "circle":
        return [[at("cx", "cy") - at("r", "r"), at("cx", "cy") + at("r", "r")]]
    if shape.tag != "path" or re.search(r"[^mlhvzq\d\s,.-]", shape.attrs["d"], re.I):
        cant_read("a yellow <%s> like this one: %s" % (shape.tag, shape.attrs))
    found, now = [], 0j
    for command, rest in re.findall(r"([a-zA-Z])([^a-zA-Z]*)", shape.attrs["d"]):
        kind, near = command.lower(), now if command.islower() else 0j
        if kind == "z":
            now = found[-1][0]
        elif kind in "hv":
            n, = numbers(rest, 1)
            now = complex(near.real + n, now.imag) if kind == "h" else complex(now.real, near.imag + n)
        else:
            n = numbers(rest, *([4] if kind == "q" else range(2, 99, 2)))
            found += [[]] if kind == "m" else []
            for x, y in zip(n[::2], n[1::2]):
                now = near + complex(x, y)
                near = now if kind != "q" and command.islower() else near
                found[-1].append(now)
        found[-1].append(now)
    return found


def place(node, svg, spot):
    """Where a spot in a node ends up in its SVG, after every turn and move."""
    for node in itertools.takewhile(lambda n: n is not svg, [node, *around(node)]):
        if node.tag == "svg" or "transform" in tidy(node.attrs.get("style")):
            cant_read("yellow or light text in an SVG inside another, or moved by a style")
        for move in reversed(re.findall(r"[^)]+\)?", node.attrs.get("transform", "").strip())):
            kind, _, rest = move.strip(" ,)").partition("(")
            if kind == "translate":
                spot += complex(*numbers(rest, 2))
            elif kind == "rotate":
                turn, *middle = numbers(rest, 1, 3)
                spot = complex(*middle) + (spot - complex(*middle)) * cmath.rect(1, math.radians(turn))
            else:
                cant_read("transform=%r on yellow or light text" % move)
    return spot


def light_on_yellow(svg, all_yellow):
    """The words in an SVG that are yellow, or that start on yellow and aren't ink. Ink drawn in between doesn't let them off."""
    yellow, boxes = [n for n in svg.all() if "yellow" in fill(n) and n.tag not in ("g", "text", "tspan")], []
    for shape, piece in ((shape, piece) for shape in yellow for piece in pieces(shape)):
        corners = [place(shape, svg, complex(one.real, two.imag)) for one in piece for two in piece]
        across, down = [c.real for c in corners], [c.imag for c in corners]
        boxes.append((min(across), min(down), max(across), max(down)))
    for text in svg.all("text"):
        x = y = 0
        for piece in [text] + text.all("tspan"):
            color, down = fill(piece), "y" if piece is text else "dy"
            unplaced = piece is not text and "x" not in piece.attrs and color not in ("ink", fill(text))
            if unplaced or {"dx", "y", "dy"} & set(piece.attrs) - {down}:
                cant_read("where %r starts" % piece.words())
            x, y = numbers(piece.attrs.get("x", str(x)), 1)[0], y + numbers(piece.attrs.get(down, "0"), 1)[0]
            if color != "ink":
                spot = place(piece, svg, complex(x, y - 4))  # 4 up from the line: the middle of a letter
                if "yellow" in color or all_yellow or any(l <= spot.real <= r and t <= spot.imag <= b for l, t, r, b in boxes):
                    yield piece.words()


def quiet_on_yellow(drawing, marks, quiet):
    """The words in --mute on yellow, outside an SVG: inside a mark, or beside an empty one laid over the grid they share.
    A thing with a background of its own is off the yellow. `quiet` is each rule that says --mute or places something in a grid."""
    def sets(node):
        reach = [found for selector, found in quiet if any(matches(node, one) for one in re.split(r"\s*,\s*", selector))]
        return ";".join(reach + [tidy(node.attrs.get("style"))])

    def color(line):
        for n in line:
            own = re.findall(r"(?<![\w-])color:([^;]+)", sets(n))
            if own or n in marks:  # a mark turns its own words to ink
                return own[-1] if own else "var(--ink)"
    for node in drawing.all():
        line = [node, *itertools.takewhile(lambda n: n.tag != "root", around(node))]
        if color(line) != "var(--mute)" or not any(isinstance(i, str) and i.strip() for i in node.inside):
            continue
        if any("--mute:var(--ink)" in sets(n) for n in line):
            continue
        for n in line:
            if n in marks or any(m in marks and not m.inside and "grid-area:" in sets(m) for m in n.parent.kids() if m is not n):
                yield node.words()
                break
            if re.search(r"(?<![\w-])background:(?!none)", sets(n)):
                break


def contrast(one, two):
    def light(color):
        parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = (p / 12.92 if p <= .04045 else ((p + .055) / 1.055) ** 2.4 for p in parts)
        return .2126 * r + .7152 * g + .0722 * b
    dark, bright = sorted((light(one), light(two)))
    return (bright + .05) / (dark + .05)


class TestPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.page = Page()
        cls.page.feed(cls.html)
        cls.halves = {name: next(s for s in cls.page.root.all("section") if s.attrs["id"] == name) for name in ("ui", "ux")}
        cls.entries = cls.page.root.all("details.g-rule")
        cls.parts = {html.unescape(part["name"]): part for groups in build.load().values()
                     for _, _, group in groups for part in group}
        cls.css = re.sub(r"base64,[^)]*", "", "".join(s.text() for s in cls.page.root.all("style")))

    def one(self, node, selector):
        """The only match, or a failure that says what's missing."""
        found = node.all(selector)
        self.assertEqual(len(found), 1, "how many %r" % selector)
        return found[0]

    def says(self, node, what):
        self.assertTrue(node.words(), "no words in %s" % what)

    def named(self, names):
        entries = [entry for entry in self.entries if name_of(entry) in names]
        self.assertEqual(len(entries), len(names))
        return entries

    def rules(self, done):
        return [entry for entry in self.named(RULES) if self.parts[name_of(entry)]["done"] == done]

    # What's made from the parts

    def test_what_is_built_is_up_to_date(self):
        """If this fails, run python3 build.py and commit what it makes."""
        made = build.outputs()
        self.assertEqual(sorted(made), ["index.html", "rules/full.md", "rules/short.md", "skills/ux-check/LICENSE", "skills/ux-check/guide.md"])
        for name, text in made.items():
            self.assertTrue((ROOT / name).read_bytes() == text.encode("utf-8"), "%s is out of date: run python3 build.py" % name)
        self.assertTrue(made == build.outputs(), "it builds something else the second time")

    def test_a_part_with_something_missing_stops_the_build(self):
        good = (build.PARTS / "ui" / "text-big-enough-to-read.html").read_text(encoding="utf-8")

        def read(text):
            with tempfile.TemporaryDirectory() as folder:
                path = pathlib.Path(folder) / "text-big-enough-to-read.html"
                path.write_text(text, encoding="utf-8")
                return build.read(path, "ui")
        self.assertTrue(read(good)["done"])
        sections = re.findall(r"^== (.+?) ==$", good, re.M)
        self.assertGreater(len(sections), 10)
        for section in set(sections) - {"style", "symbols"}:
            with self.subTest(gone=section), self.assertRaisesRegex(build.Wrong, "no " + re.escape(section)):
                read(re.sub(r"(?ms)^== %s ==$.*?(?=^== |\Z)" % re.escape(section), "", good))
        for what, old, new in (
                ("no name", "name: Text big enough to read\n", ""),
                ("a status it doesn't know", "status: done", "status: nearly"),
                ("a section nothing uses", "== why ==", "== because =="),
                ("a tag left open", '<div class="name">Tonight’s drinks</div>', '<div class="name">Tonight’s drinks'),
                ("a written-in color", "padding: 0 16px;", "padding: 0 16px; color: #123456;"),
                ("tiny text with no reason", "small text: too small to read is the lesson\n", ""),
                ("something that runs", '<div class="name">', '<div class="name" onclick="x()">'),
                ("a real button in a drawing", '<div class="name">Tonight’s drinks</div>', "<button>Order</button>"),
                ("one of the page's own classes", '<div class="name">', '<div class="g-l">'),
                ("an id another part could use", 'id="text-big-enough-to-read-glass"', 'id="glass"'),
                ("a number that isn't in its line", "number: 16|px", "number: 18|px"),
                ("no link", '<a href="https://designsystem', '<a href="http://designsystem'),
                ("a style that gets out of its rule", ".menu { flex", "} .btn { } .x { }\n.y {\n.menu { flex"),
                ("a style that closes what it didn't open", ".menu { flex", "} .btn { } .x {\n.menu { flex"),
                ("a bracket hidden in quotes", ".menu { flex", ".x { content: \"{\"; } }\n.menu { flex"),
                ("a comment that's never closed", ".menu { flex", "/* .menu { flex"),
                ("tiny text in the short way of writing it", "font-weight: 600; }", "font: 700 8px/1.2 inherit; }"),
                ("tiny text in rem", "font-size: 24px", "font-size: .5rem"),
                ("a size that can't be checked", "font-size: 24px", "font-size: 50%"),
                ("a slip in a size", "font-size: 24px", "font-size: 2.4.px"),
                ("tiny text in single quotes", '<div class="name">', "<div class=\"name\" style='font-size:8px'>"),
                ("tiny text in no quotes", '<div class="name">', '<div class="name" style=font-size:8px>'),
                ("tiny text in a character code", '<div class="name">', '<div class="name" style="font-size&#58;8px">'),
                ("tiny text in an SVG", '<div class="name">', "<svg><text font-size='8'>x</text></svg><div class=\"name\">"),
                ("tiny text in a strong voice", "font-size: 24px", "font-size: 8px !important"),
                ("tiny text in after a percentage", "font-weight: 600; }", "font: 700 75% 8px/1.2 var(--text); }"),
                ("a backslash", '<div class="name">', '<div class="name" style="color:v\\61r(--ink)">'),
                ("something from outside, in codes", '<div class="name">', '<div class="name" style="background:u&#114;l(x)">'),
                ("something from outside", "padding: 0 16px;", "padding: 0 16px; background: URL(//example.com/x);"),
                ("another way to load it", ".menu { flex", "@IMPORT \"x.css\";\n.menu { flex"),
                ("a picture from outside", 'href="#text-big-enough-to-read-glass"', 'href="x.svg#glass"')):
            with self.subTest(what), self.assertRaises(build.Wrong):
                self.assertIn(old, good)
                bad = good.replace(old, new, 1)
                read(bad.replace("small text: too small to read is the lesson\n", "") if "text in" in what else bad)
        for fine in ("font-size: 1.5rem", "font-size: 24px !important", "font: 900 75% 24px/1 var(--text)"):
            self.assertTrue(read(good.replace("font-size: 24px", fine)), fine)

    def test_whatever_goes_wrong_the_message_names_the_part(self):
        def broken(*_):
            raise ValueError("could not convert string to float")
        for job in ("look_over", "row", "entry_text", "in_short", "scoped"):
            with self.subTest(job), unittest.mock.patch.object(build, job, broken):
                with self.assertRaisesRegex(build.Wrong, r"parts/ui/text-big-enough-to-read\.html: .*could not convert"):
                    build.outputs()

    def test_a_tip_needs_a_title_and_a_blank_line_does_no_harm(self):
        good = (build.PARTS / "ux" / "user-interview.html").read_text(encoding="utf-8")

        def read(text):
            with tempfile.TemporaryDirectory() as folder:
                path = pathlib.Path(folder) / "user-interview.html"
                path.write_text(text, encoding="utf-8")
                return dict(build.read(path, "ux"), n=1)
        tip = "<b>Know what you’re after</b> "
        self.assertIn(tip, good)
        with self.assertRaisesRegex(build.Wrong, "tips and tricks"):
            read(good.replace(tip, ""))
        self.assertEqual(build.entry_text(read(good.replace(tip, "\n" + tip))), build.entry_text(read(good)))

    # Names, order and numbers

    def test_every_entry_is_in_its_group_in_order_and_numbered(self):
        for half, want in (("ui", UI_GROUPS), ("ux", {**LAW_GROUPS, **METHOD_GROUPS})):
            groups = self.halves[half].all("section.g-group")
            got = [(self.one(g, "h3").words(), [name_of(e) for e in g.all("details")]) for g in groups]
            self.assertEqual(got, [(group, list(names)) for group, names in want.items()])
            numbers = [self.one(e, "summary h4 b").words() for g in groups for e in g.all("details")]
            self.assertEqual(numbers, [str(n + 1) for n in range(sum(map(len, want.values())))])
        self.assertEqual(len(self.entries), len(RULES) + len(LAWS) + len(METHODS))

    def test_each_half_opens_with_its_count_and_links_to_its_groups(self):
        for name, half in self.halves.items():
            groups = half.all("section.g-group")
            jump = self.one(half, "nav.g-jump")
            self.assertEqual(shown(jump), ["#" + g.attrs["id"] for g in groups])
            first, about = 1, [" " + words for words in ABOUT_GROUPS] if name == "ux" else [""] * len(groups)
            self.assertEqual(len(about), len(groups))
            for link, group, words in zip(jump.all("a"), groups, about):
                last = first + len(group.all("details")) - 1
                self.assertEqual(link.words(), "%s %d to %d%s" % (self.one(group, "h3").words(), first, last, words))
                first = last + 1
            count = self.one(half, "div.g-note p").words()
            want = "%d rules." % len(RULES) if name == "ui" else "%d laws and %d methods." % (len(LAWS), len(METHODS))
            px = " “px” is short for pixel, the unit screens are measured in." if name == "ui" else ""
            self.assertEqual(count, want + " Yellow marks the spot in every drawing. A dashed yellow box means something’s missing." + px)

    def test_the_name(self):
        self.assertIn("<title>A field guide to UI &amp; UX</title>", self.html)
        self.assertEqual(self.one(self.page.root, "h1").words(), "A field guide to UI & UX")
        self.assertEqual(shown(self.one(self.page.root, "nav.g-bar")), ["#ui", "#ux", "#copy"])

    # The rows

    def test_every_entry_is_whole_when_closed(self):
        for entry in self.entries:
            with self.subTest(entry=name_of(entry)):
                self.assertNotIn("open", entry.attrs, "an entry starts closed")
                line = self.one(entry, "summary span.g-say")
                self.says(line, "its one line")
                self.assertEqual(self.one(entry, "summary span.g-tog").words(), "OpenClose")
                number = RULES.get(name_of(entry), (None,))[0]
                if number:
                    self.assertIn(number, " ".join(b.words() for b in line.all("b")), "its number, in bold")
                    self.assertNotRegex(" ".join(b.words() for b in line.all("b")), r"\d [a-z]{4,}", "only the number is bold")
                kept = " ".join(s.words() for s in line.all("span.g-keep"))
                for whole in [b.words() for b in line.all("b")] + re.findall(
                        r"\d[\d.]* to \d[\d.]*\b|\d+ milliseconds", line.words()):
                    self.assertIn(whole, kept, "it can split across lines")
        self.assertIn(".g-keep { display: inline-block; }", self.css)

    def shots(self, entry):
        """The two drawings of a pair, broken then followed, each with what goes round it."""
        figures = self.one(entry, "div.g-pair").kids("figure")
        self.assertEqual([self.one(f, "p.g-mark").words() for f in figures], ["Broken", "Followed"])
        for figure in figures:
            self.assertGreaterEqual(self.one(figure, "div.g-frame div.g-draw").marks(), 3, "a gutted drawing")
            self.says(self.one(figure, "figcaption"), "a caption")
        drawings = [self.parts[name_of(entry)][side + ": drawing"] for side in ("broken", "followed")]
        self.assertNotEqual(*drawings, "the two drawings are the same")
        return figures

    def notes(self, entry, left, right):
        """Each heading, with words of its own, on the side it belongs."""
        box = self.one(entry, "div.g-notes")
        for side, want in (("div.g-l", left), ("div.g-r", right)):
            side, = box.kids(side)
            self.assertEqual([h.words() for h in side.all("h5")], want)
        for heading in box.all("h5"):
            self.assertGreater(len(heading.parent.words()), len(heading.words()) + 10, heading.words())

    def source(self, entry, pages, label=""):
        box = self.one(entry, "div.g-src")
        words = self.one(box, "div.g-l").words()
        self.assertTrue(words.startswith(label), "what backs it")
        self.assertGreater(len(words), len(label) + 5, "no words before the link")
        *links, back = shown(box)
        self.assertEqual(shown(entry), [*links, back], "a link outside the source")
        self.assertEqual(back, "#" + entry.attrs["id"], "the way back, after the source's links")
        self.assertEqual(box.all("a")[-1].words(), "Back to the top of " + name_of(entry))
        self.assertTrue(links and len(set(links)) == len(links) and set(links) <= set(pages), links)
        for link in box.all("a"):
            self.says(link, "the source's link")
        self.assertRegex(self.css, r"\.g-src a \{[^}]*min-height: 48px", "a link too thin for a thumb")
        return links

    def yellow(self, part):
        """Each drawing, and its yellow marks. There has to be one in every drawing, so in both of a pair."""
        own, found = [], []
        for selector, sets, nested in rules_in(part.get("style", "")):
            if "var(--yellow)" in sets:
                own += cant_read("yellow in a rule inside another") if nested else re.split(r"\s*,\s*", selector)
        for name in ("drawing", "broken: drawing", "followed: drawing"):
            if name in part:
                drawing = Page()
                drawing.feed(part[name])
                marks = [n for n in drawing.root.all() if {*n.classes} & MARKS or any(matches(n, one) for one in own)
                         or any("var(--yellow)" in tidy(value) for value in n.attrs.values())
                         or n.tag == "i" and "meter" in n.parent.classes]
                self.assertTrue(marks, "no yellow on the spot in == %s ==" % name)
                found.append((drawing.root, marks))
        return found

    def test_every_finished_ui_rule_has_all_its_parts(self):
        for rule in self.rules(done=True):
            name = name_of(rule)
            with self.subTest(rule=name):
                part, (number, pages) = self.parts[name], RULES[name]
                for figure in self.shots(rule):
                    drawing = self.one(figure, "div.g-true")
                    self.assertEqual(drawing.attrs.get("role"), "img")
                    self.assertGreater(len(drawing.attrs.get("aria-label", "")), 30, "what the drawing shows, in words")
                    self.assertEqual(figure.all("div.g-zoom"), [], "a UI drawing is never enlarged")
                self.yellow(part)
                huge = rule.all("p.g-big")
                self.assertEqual([re.sub(r"\s", " ", h.text()) for h in huge], [number] if number else [])
                self.notes(rule, ["Why", "Check it"], ["Tell your AI"])
                self.source(rule, pages, part["backing"] + ".")

    def test_every_ui_rule_is_finished(self):
        self.assertEqual([name_of(rule) for rule in self.rules(done=False)], [], "still to do")

    def test_every_law_has_both_drawings_and_all_its_parts(self):
        for law in self.named(LAWS):
            with self.subTest(law=name_of(law)):
                self.shots(law)
                self.yellow(self.parts[name_of(law)])
                self.notes(law, ["When it matters", "Broken when"], ["Do this"])
                self.source(law, [LAWS[name_of(law)]])

    def test_every_method_has_its_description_drawing_and_tips(self):
        for method in self.named(METHODS):
            with self.subTest(method=name_of(method)):
                self.notes(method, ["What it is"], ["Tips and tricks"])
                brief = self.one(method, "summary span.g-say").words()
                self.assertGreater(len(self.one(method, "div.g-l div p").words()), len(brief), "no fuller than its one line")
                figure = self.one(method, "div.g-l figure")
                self.assertGreaterEqual(self.one(figure, "div.g-zoom svg.d").marks(), 5, "a gutted drawing")
                self.yellow(self.parts[name_of(method)])
                self.says(self.one(figure, "figcaption"), "its caption")
                tips = self.one(method, "div.g-r ul").kids("li")
                self.assertGreaterEqual(len(tips), 3)
                for tip in tips:
                    self.says(self.one(tip, "b"), "a tip's title")
                    self.assertGreater(len(tip.words()), len(self.one(tip, "b").words()), "a title with no tip")
                self.source(method, [METHODS[name_of(method)]])

    def test_what_a_pair_shares_stays_put(self):
        """A picture placed in both drawings of a pair sits in the same spots in each, so only the lesson differs."""
        def spot(use):
            """Where it's placed: by itself, and by each svg or g around it."""
            chain, node = [], use
            while node.tag in ("use", "svg", "g"):
                chain += [(a, node.attrs[a]) for a in ("x", "y", "transform") if a in node.attrs]
                node = node.parent
            return tuple(chain)

        def spots(figure):
            """Each picture -> how many times it's in each spot."""
            found = {}
            for use in figure.all("div.g-draw use"):
                found.setdefault(use.attrs["href"], Counter())[spot(use)] += 1
            return found
        compared = 0
        for entry in self.named(LAWS) + self.rules(done=True):
            broken, followed = (spots(figure) for figure in self.shots(entry))
            for picture in broken.keys() & followed.keys():
                fewer, more = sorted((broken[picture], followed[picture]), key=lambda c: sum(c.values()))
                if not any([*fewer, *more]):
                    continue  # the page's layout puts it there, not a number we can read
                compared += 1
                with self.subTest(entry=name_of(entry), picture=picture):
                    self.assertEqual(fewer - more, Counter(), "in one drawing and not in the other")
        self.assertTrue(compared, "nothing was compared")

    # Copying

    def test_what_is_copied_is_what_is_in_the_markdown_files(self):
        for name in ("short", "full"):
            text = next(n for n in self.page.root.all("pre") if n.attrs.get("data-text") == name).text()
            self.assertTrue(text == (ROOT / "rules" / (name + ".md")).read_text(encoding="utf-8"), "not the same as %s.md" % name)
        pieces = Counter(n.attrs["data-text"] for n in self.page.root.all() if "data-text" in n.attrs)
        self.assertEqual(set(pieces.values()), {1}, "two texts with one name")
        buttons = [b.attrs["data-copy"] for b in self.page.root.all("button") if "data-copy" in b.attrs]
        self.assertEqual({name for button in buttons for name in button.split()} - set(pieces), set(), "nothing to copy")
        self.assertTrue({"short", "full"} <= set(buttons))

    def copied(self, button):
        """What a button copies: the text of each piece it names, one after the other."""
        texts = {n.attrs["data-text"]: n for n in self.page.root.all() if "data-text" in n.attrs}
        return "".join(texts[name].text() for name in button.attrs["data-copy"].split())

    def test_each_half_copies_its_half_of_the_short_version(self):
        short = (ROOT / "rules" / "short.md").read_text(encoding="utf-8")
        lead, ui, ux = re.split(r"(?=\n## )", short)
        self.assertIn("Follow these when", lead)
        for name, text in (("ui", ui), ("ux", ux)):
            self.assertEqual(self.copied(self.one(self.halves[name], "div.g-note button")), lead + text)

    def test_what_a_row_copies_makes_sense_on_its_own(self):
        full = (ROOT / "rules" / "full.md").read_text(encoding="utf-8")
        for entry in self.entries:
            if not self.parts[name_of(entry)]["done"]:
                continue
            with self.subTest(entry=name_of(entry)):
                lead, text = self.copied(self.one(entry, "button")).split("\n\n", 1)
                self.assertRegex(lead, r"^One %s from A field guide to UI & UX\. (?:Follow|Use) it " % self.parts[name_of(entry)]["kind"])
                self.assertIn(build.ADDRESS, lead)
                self.assertRegex(text, r"^#### U[IX] \d+\. %s\n" % re.escape(name_of(entry)))
                self.assertIn(text, full, "not its text in full.md")
                self.assertEqual(text.count("#### "), 1, "another entry's text is in it")

    def test_the_short_version_is_one_line_for_each_rule_and_law(self):
        short = (ROOT / "rules" / "short.md").read_text(encoding="utf-8")
        got = re.findall(r"^- \*\*(.+?):\*\* (.+)$", short, re.M)
        self.assertEqual([name for name, _ in got], [*RULES, *LAWS], "just the name, with no number after it")
        for name, words in got:
            with self.subTest(entry=name):  # give it an == in short == section if this fails
                self.assertNotRegex(words, r"^(?!If )\w+ (?:it|them|this)\b|\bThis (?:pair|one)\b", "it points at something that isn't there")
        full = (ROOT / "rules" / "full.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^#### U[IX] \d+\. (.+)$", full, re.M), [*RULES, *LAWS, *METHODS])
        self.assertNotIn("In short", full)

    def test_the_full_version_has_the_numbers_on_the_page(self):
        """The /ux-check skill reports by these numbers, and links to a row by turning its name into its address."""
        full = (ROOT / "rules" / "full.md").read_text(encoding="utf-8")
        on_page = []
        for half in ("ui", "ux"):
            for entry in self.halves[half].all("details"):
                number = self.one(entry, "summary h4 b").words()
                on_page.append("%s %s. %s" % (half.upper(), number, name_of(entry)))
                plain = unicodedata.normalize("NFD", name_of(entry)).encode("ascii", "ignore").decode().lower()
                address = re.sub(r"[^a-z0-9]+", "-", plain).strip("-")
                self.assertEqual(entry.attrs["id"], address)
        self.assertEqual(re.findall(r"^#### (.+)$", full, re.M), on_page)
        self.assertEqual(len(on_page), 82)

    # The page's own promises

    def test_scripts_only_copy_and_remember_the_color(self):
        page = {name: (ROOT / "parts" / "page" / name).read_text(encoding="utf-8").strip() for name in ("colors.js", "copy.js")}
        scripts = [s.text().strip() for s in self.page.root.all("script")]
        self.assertEqual(scripts[1:], [page["colors.js"], page["copy.js"]])
        self.assertEqual(scripts[0], "document.documentElement.className = 'g-scripts'; /* lets the copy buttons show */")
        self.assertEqual(len(self.page.runs), len(scripts), "something else runs, such as an on... handler")
        self.assertNotIn("javascript:", self.html.lower())
        for script in scripts:
            self.assertNotRegex(script, r"fetch|XMLHttp|WebSocket|Beacon|import|eval|Function\(|cookie|https?:")

    def test_a_copy_button_can_grow_with_its_words(self):
        script = (ROOT / "parts" / "page" / "copy.js").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"button\.style\.(\w+)", script)), {"minHeight"}, "a set height cuts the words when the text is big")

    def test_with_scripts_off_nothing_shows_that_would_do_nothing(self):
        self.assertIn("html:not(.g-scripts) :is(.g-js, [data-copy]), .g-scripts .g-no-js { display: none; }", self.css)
        others = [b for b in self.page.root.all("button") if "data-copy" not in b.attrs]
        self.assertEqual([b.words() for b in others], ["Close"])
        dialog = self.one(self.page.root, "dialog")  # only a script opens it
        self.assertNotIn("open", dialog.attrs)
        self.assertEqual(dialog.all("button"), others)
        self.assertEqual(len(self.one(self.page.root, "div.g-no-js").all("a")), 2)
        choices = [i.attrs["id"] for i in self.page.root.all("input")]
        self.assertEqual(choices, ["c-blue", "c-old", "c-stone"])
        for choice in choices[1:]:
            self.assertIn("html:has(#%s:checked)" % choice, self.css)

    def test_nothing_loads_from_outside(self):
        self.assertEqual(self.page.loads, [])
        in_css = re.findall(r"(?i)(?:url|image-set|(?<![\w-])src)\(\s*['\"]?([^)'\"]{1,40})", self.html)
        self.assertEqual(len(in_css), 2, "the two fonts")
        self.assertEqual([u for u in in_css if not u.startswith("data:")], [])
        self.assertNotIn("@import", self.html.lower())

    def test_everything_pointed_at_is_there_once(self):
        ids = Counter(n.attrs["id"] for n in self.page.root.all() if "id" in n.attrs)
        self.assertEqual([i for i, n in ids.items() if n > 1], [])
        pointed = {n.attrs["href"][1:] for n in self.page.root.all() if n.attrs.get("href", "").startswith("#")}
        self.assertEqual(pointed - set(ids), set())

    def test_a_phone_leaves_made_up_numbers_alone(self):
        """Safari on an iPhone turns phone numbers, dates and addresses into links, in a color nobody can read on yellow."""
        meta = [m.attrs["content"] for m in self.page.root.all("meta") if m.attrs.get("name") == "format-detection"]
        self.assertEqual(meta, ["telephone=no, date=no, address=no, email=no"])

    def test_words_in_a_drawing_wrap_the_same_in_every_browser(self):
        """With "pretty", Safari gave No box inside a box a line more than Chrome, and a frame ran through it."""
        self.assertTrue(".g-draw p { text-wrap: wrap; }" in self.css, "a drawing's words wrap the page's way")
        for name, part in self.parts.items():
            for key in ("drawing", "broken: drawing", "followed: drawing", "style"):
                self.assertNotRegex(part.get(key, ""), r"text-wrap(?:-style)?:\s*(?:pretty|auto)", name)

    def test_a_dashed_box_has_dashes_on_all_four_sides_on_an_iphone(self):
        """Safari there left out the sides of the one enlarged dashed box with square corners."""
        self.assertIn("\n.miss.news { border-radius: 2px; }", self.parts["Selective Attention"]["style"])

    def test_no_pure_white(self):
        white = re.compile(
            r"(?:#|%23)(?:f{3,4}|f{6}|f{8})\b|rgba?\(\s*255[\s,]+255[\s,]+255"
            r"|(?:fill|stroke|color|background)\s*[:=]\s*['\"]?\s*white\b", re.I)
        found = [(n, m.group()) for n, line in enumerate(self.html.splitlines(), 1)
                 if "base64," not in line for m in white.finditer(line)]
        self.assertEqual(found, [])

    def test_a_drawing_shown_in_gray_is_all_gray(self):
        """What's behind a gray filter keeps its color, so the box that's gray needs a background of its own."""
        for name, part in self.parts.items():
            for rule in re.findall(r"\{([^{}]*grayscale[^{}]*)\}", part.get("style", "")):
                self.assertIn("background: var(--screen)", rule, name)

    def test_the_red_and_green_dots_turn_the_same_gray(self):
        """In "Color is never the only clue", nobody can tell them apart once the color's gone, in any set."""
        def gray(color):
            return round(sum(int(color[i:i + 2], 16) * share for i, share in ((1, .2126), (3, .7152), (5, .0722))))
        reds = re.findall(r"--red: (#[0-9a-f]{6})", self.css)
        greens = re.findall(r"--free: (#[0-9a-f]{6})", self.parts["Color is never the only clue"]["style"])
        self.assertEqual(len(reds), 3)
        self.assertEqual([gray(green) for green in greens], [gray(red) for red in reds])

    def test_the_box_for_a_blocked_copy_fits_a_small_window(self):
        self.assertRegex(self.css, r"\.g-byhand \{[^}]*max-height: calc\(100dvh - 32px\)")
        self.assertRegex(self.css, r"\.g-byhand textarea \{[^}]*flex: 0 1 auto; min-height: 48px", "it has to give way")
        self.assertIn("html:has(.g-byhand[open]) { overflow: hidden; width: calc(100% - var(--scroll-bar, 0px)); }", self.css,
                      "the page behind it moves")

    def test_the_bar_says_which_half_you_are_in(self):
        self.assertRegex(self.css, r"\.g-bar \{[^}]*scroll-target-group: auto")
        self.assertRegex(self.css, r"\.g-bar a[^{]*:target-current \{ box-shadow")

    def under(self, media):
        """What page.css sets under one @media line, every time that line comes up."""
        page = (ROOT / "parts" / "page" / "page.css").read_text(encoding="utf-8")
        page = re.sub(r" */\*.*?\*/", "", page, flags=re.S)
        found = re.findall(r"^@media %s \{(?:\n(.*?)^\}| ([^\n]*)\}$)" % re.escape(media), page, re.S | re.M)
        self.assertTrue(found, media)
        return "\n".join(map("".join, found))

    def test_the_copy_section_says_where_to_paste(self):
        copy = next(s for s in self.page.root.all("section") if s.attrs["id"] == "copy")
        self.assertEqual([p.words() for p in copy.all("p.g-js")], [
            "You get one line for each rule and law. Paste them into a chat with your AI and type “Follow these from now on.” The 9 methods aren’t in there, but “Copy everything”, under More, has them.",
            "Using a coding tool? Ask it to save them in its instructions file, often called CLAUDE.md or AGENTS.md."])
        items = self.one(copy, "details.g-more").all("li")
        self.assertEqual([self.one(i, "b").words() for i in items], ["Copy everything", "Open in Claude", "Open in ChatGPT"])
        self.assertEqual([self.one(i, "small").words() for i in items[1:]], ["Starts a chat about using these on your app"] * 2)
        menu = [a.attrs["href"] for a in copy.all("li a")]
        self.assertEqual([a.attrs["href"] for a in self.one(copy, "div.g-no-js").all("a")], menu, "the same links with scripts off")

    def test_the_skill_has_its_own_button_with_scripts_on_or_off(self):
        link = self.one(self.page.root, "div.g-skill a")
        self.assertEqual(link.words(), "Get the skill")
        self.assertEqual(link.attrs["href"], "https://github.com/tiny-tunnel-dot/ui-ux-guide#get-the-skill")
        self.assertFalse(any({"g-js", "g-no-js"} & set(n.classes) for n in [link, *around(link)]))
        self.assertIn("\n## Get the skill\n", (ROOT / "README.md").read_text(encoding="utf-8"), "the button goes to this heading")

    def test_no_two_copy_buttons_copy_the_same_thing(self):
        copies = Counter(b.attrs["data-copy"] for b in self.page.root.all("button") if "data-copy" in b.attrs)
        self.assertEqual([what for what, times in copies.items() if times > 1], [])

    def test_the_copy_icon_is_only_on_what_copies_and_no_icon_is_left_over(self):
        for use in self.page.root.all("use"):
            if use.attrs["href"] == "#g-copy":
                self.assertTrue(any("data-copy" in n.attrs for n in around(use)), "a copy icon on something that doesn't copy")
        icons = {s.attrs["id"] for s in self.page.root.all("symbol") if s.attrs["id"].startswith("g-")}
        self.assertEqual(icons, {u.attrs["href"][1:] for u in self.page.root.all("use") if u.attrs["href"].startswith("#g-")})

    def test_the_bar_goes_to_the_copy_section_and_says_its_whole_name(self):
        link = self.one(self.page.root, "nav.g-bar").all("a")[-1]
        self.assertEqual(link.attrs["href"], "#copy")
        self.assertEqual([(s.words(), s.attrs.get("aria-hidden")) for s in link.kids("span")],
                         [("Copy", "true"), ("Give these rules to your AI", None)])
        self.assertNotRegex(self.css, r"\.g-(?:long|to-copy) \{[^}]*display: none", "it tells the browser the top from the UI half")
        self.assertIn("visibility: hidden", self.under("(max-width: 22.45em)"), "in em, or big text runs off the side")
        self.assertIn(".g-short { display: none; }", self.under("(min-width: 75em)"))
        hidden = re.search(r"\.g-bar \.g-to-copy (\{.*?\})", self.under("(max-width: 22.45em)")).group(1)
        self.assertIn("html:not(.g-scripts) .g-bar .g-to-copy " + hidden, self.under("(max-width: 74.99em)"),
                      "with scripts off there's nothing to copy")

    def test_the_small_button_in_a_ux_drawing_is_as_tall_as_the_others(self):
        """38 in the drawing is 44 or more on a phone 390 wide."""
        tall = {}
        for selector, sets, _ in rules_in((ROOT / "parts" / "page" / "drawings.css").read_text(encoding="utf-8")):
            if selector in (".g-zoom .btn", ".g-zoom .btn.sm"):
                for size in re.findall(r"(?<![\w-])(?:min-|max-)?height:([^;]+)", sets):
                    tall.setdefault(selector, []).append(size)
        self.assertEqual(tall.pop(".g-zoom .btn"), ["38px"])
        self.assertIn(tall, ({}, {".g-zoom .btn.sm": ["38px"]}), "a thumb misses it")

    def test_the_bar_is_as_tall_as_two_underlined_lines(self):
        """A jump lands by --bar, so the bar can't outgrow it."""
        tall, lines = (float(re.search(r, self.css).group(1)) for r in (r"--bar: ([\d.]+)rem", r"\.g-bar \{[^}]*line-height: ([\d.]+)"))
        self.assertGreaterEqual(lines, 1.3, "the line under a link runs into the words below it")
        self.assertGreaterEqual(tall * 16 + .01, 2 * lines * 16 + 16)
        self.assertNotRegex(self.css, r"\.g-bar a[^{]*\{[^}]*text-decoration: none")

    def test_a_long_name_splits_only_on_its_closed_row(self):
        split = {name_of(e): self.one(e, "h4 span").words() for e in self.entries if HIDDEN_BREAK in e.text()}
        self.assertEqual(split, {"Law of Uniform Connectedness": "Law of Uniform Connected\u00adness",
                                 "Discoverability": "Discover\u00adability"})
        self.assertEqual(self.page.root.text().count(HIDDEN_BREAK), 2)
        told = {name_of(e): self.one(e, "h4").attrs["aria-label"] for e in self.entries if "aria-label" in self.one(e, "h4").attrs}
        self.assertEqual(told, {name_of(e): "%s %s" % (self.one(e, "h4 b").words(), name_of(e)) for e in self.named(split)},
                         "a screen reader gets the plain name, with its number")
        self.assertFalse(any(HIDDEN_BREAK in (value or "") for n in self.page.root.all() for value in n.attrs.values()))
        for name in ("short", "full"):
            self.assertNotIn(HIDDEN_BREAK, (ROOT / "rules" / (name + ".md")).read_text(encoding="utf-8"))
        script = (ROOT / "parts" / "page" / "copy.js").read_text(encoding="utf-8")
        self.assertIn(r"querySelector('h4 span').textContent.replace(/\u00ad/g, '')", script, "it's read out")

    def test_copied_stays_until_the_next_copy(self):
        script = (ROOT / "parts" / "page" / "copy.js").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"setTimeout\(", script)), len(re.findall(r"quiet = setTimeout\(", script)),
                         "only the words for screen readers have a clock")
        self.assertIn("if (copied) copied.rest();", script)
        self.assertIn("addEventListener('resize'", script, "its height was measured in a window that's gone")

    def test_open_has_its_word_at_every_width(self):
        self.assertNotRegex(self.css, r"\.g-tog > span \{[^}]*clip-path")
        phone = self.under("(max-width: 599px)")
        self.assertRegex(phone, r"\.g-tog \{[^}]*left: calc\(var\(--side\) \+ 1\.3 \* var\(--name\) \+ 8px\)[^}]*color: var\(--ink\)")

    def test_the_sizes_that_are_settled(self):
        wide, widest, phone = (self.under("(%s)" % m) for m in ("min-width: 1100px", "min-width: 87.5em", "max-width: 759px"))
        self.assertIn("h1 { font-size: clamp(12rem, 16vw, 20rem);", wide)
        self.assertRegex(wide, r"\.g-lead \{[^}]*padding-bottom: 48px")
        self.assertIn(".g-big { font-size: min(160px, 47vw / var(--wide)); }", wide)
        self.assertRegex(widest, r"figcaption \{[^}]*align-self: start")
        for side in ("left", "right"):
            self.assertIn("padding-%s: max(var(--side), 100%% - var(--gap) - var(--col))" % side, widest)
        self.assertIn(".g-note { grid-template-columns: minmax(0, 1fr);", phone)
        self.assertIn(".g-src { margin-top: -1px; padding-top: 1px; }", self.under("(max-width: 1099px)"))

    def test_an_outline_button_fills_under_a_mouse(self):
        for button in (".g-btn", ".g-more summary"):
            self.assertIn("@media (hover: hover) { %s:hover { background: var(--light); color: var(--ink); } }" % button, self.css)
        self.assertRegex(self.css, r"\.g-btn\[data-copied\]:hover \{ background: var\(--pale\)")

    def test_two_fonts_and_no_third(self):
        self.assertEqual(set(re.findall(r"@font-face \{\s*font-family: '([^']+)'", self.css)), {"Overpass", "Roboto Serif"})
        used = re.findall(r"(?<![\w-])font(?:-family)?: ([^;}]+)", re.sub(r"@font-face \{.*?\}", "", self.css, flags=re.S))
        for font in used:
            self.assertRegex(font, r"var\(--(?:text|head)\)$|^inherit$", "a font that isn't one of the two")

    def test_things_you_tap_side_by_side_never_touch(self):
        """At least 8px between one and the next. Rows in a list may touch: the closed rows, and the copy menu's."""
        for selector, gap in ((r"\.g-pick", "gap: 8px"), (r"\.g-pick", "margin: 0 auto 8px"), (r"\.g-split", "gap: 8px"),
                              (r"\.g-jump > ul", "gap: 8px"), (r"\.g-src p \+ p", "margin-top: 8px")):
            with self.subTest(what=selector, gap=gap):
                self.assertRegex(self.css, r"(?m)^%s \{(?:[^}]*;)? %s;" % (selector, gap))
        self.assertRegex(self.css, r"@media \(max-width: 359px\) \{[^@]*\.g-bar \{ --gap: 16px; \}", "UI and UX in the bar")

    def test_row_numbers_and_wide_rows_follow_the_text_size(self):
        self.assertRegex(self.css, r"\.g-rule h4 \{ display: grid; grid-template-columns: 1\.3em minmax\(0, 1fr\); gap: 8px;")
        self.assertNotRegex(self.css, r"min-width: 1[4-9]\d\dpx", "in em, or big text runs off the side")

    def test_lines_are_about_66_characters_at_most(self):
        self.assertIn(".g-note p, .g-say, .g-notes p, .g-notes li, .g-src p { max-width: 29em; }", self.css)
        for wide in re.findall(r"max-width: ([\d.]+)em; \}", self.css):
            self.assertLessEqual(float(wide), 30)

    def test_only_the_main_button_is_solid(self):
        solid = re.findall(r"(?m)^(\.g-(?:btn|main|more summary)) \{[^}]*background: var\(", self.css)
        self.assertEqual(solid, [".g-main"], "the others are outlines")

    def test_captions_and_the_opening_sentence_have_room_between_lines(self):
        """1.5, from the page or their own. On a wide screen the opening sentence is a headline."""
        page = (ROOT / "parts" / "page" / "page.css").read_text(encoding="utf-8")
        self.assertRegex(page, r"(?m)^body \{[^}]*font: 400 [\d.]+rem/1\.5 ")
        phone, wide = page.split("@media (min-width: 1100px) {\n  .g-bar")
        for css, words in ((page, "figcaption"), (phone, r"\.g-lead")):
            sets = re.findall(r"(?m)^[^{}\n]*%s(?![\w-])[^{}]*\{([^}]*)\}" % words, css)
            self.assertTrue(sets, words)
            for size in re.findall(r"line-height: ([\d.]+)|font:[^;]*/([\d.]+)", " ".join(sets)):
                self.assertGreaterEqual(float("".join(size)), 1.5, words)

    def test_gaps_come_from_one_list(self):
        css = re.sub(r"\.g-frame \{[^}]*\}", "", (ROOT / "parts" / "page" / "page.css").read_text(encoding="utf-8"))
        css = re.sub(r"margin-top: -1px;(?: padding-top: 1px;)?", "", css)  # a dark block over the one above it, not a gap
        gaps = re.findall(r"(?<![\w-])(?:gap|column-gap|row-gap|(?:padding|margin)[\w-]*|--gap|--side): ([^;}]+)", css)
        used = {int(px) for gap in gaps for px in re.findall(r"(?<![\w.])(\d+)px", gap)}
        self.assertEqual(used - {0, 8, 16, 24, 32, 48, 64, 96, 128}, set())

    def test_text_stands_out_in_all_three_color_sets(self):
        sets = re.findall(r"(?::root|html:has\(#c-\w+:checked\)) \{(\s*--light:[^}]+)\}", self.css)
        self.assertEqual(len(sets), 3)
        yellow, = re.findall(r"--yellow: (#[0-9a-f]{6})", self.css)  # once, so it's the same in all three
        for colors in sets:
            color = dict(re.findall(r"--([\w-]+): (#[0-9a-f]{6})", colors), yellow=yellow)
            for text, behind in (("ink", "light"), ("dark", "light"), ("pale", "dark"), ("light", "dark"), ("light", "ink"),
                                 ("ink", "pale"), ("ink", "screen"), ("pale", "ink"), ("screen", "ink"), ("screen", "red"),
                                 ("mute", "screen"), ("mute", "soft"), ("mute", "line"),
                                 ("ink", "yellow")):
                with self.subTest(set=color["light"], text=text, behind=behind):
                    self.assertGreaterEqual(contrast(color[text], color[behind]), 4.5)
            self.assertGreaterEqual(contrast(color["edge"], color["screen"]), 3)

    def test_on_the_dark_side_only_what_you_can_tap_has_the_button_color(self):
        """One color, one job. Headings and big numbers there take the plain text color."""
        page = (ROOT / "parts" / "page" / "page.css").read_text(encoding="utf-8")
        light = {selector for selector, sets, _ in rules_in(page) if re.search(r"(?:^|;)(?:color|--over):var\(--light\)", sets)}
        self.assertEqual(light, {".g-r a", ".g-btn", ".g-more summary", ".g-tog",
                                 ".g-rule:not([open]) > summary:hover .g-tog",  # on a phone, where its side turns dark
                                 ".g-pick label:nth-of-type(2)",
                                 ".g-pick label:nth-of-type(3)"}, "words in the button color")
        self.assertNotRegex(page, r"--[xy]: var\(--pale\)", "a color's square and line match its name")
        crossing, = [sets for selector, sets, _ in rules_in(page) if selector == ".g-cut" and "background-clip:text" in sets]
        self.assertIn("linear-gradient(90deg,var(--dark)50%,var(--over,var(--pale))50%)", crossing, "a heading that crosses the line")

    def test_movement_is_quick_and_stops_when_asked(self):
        page = (ROOT / "parts" / "page" / "page.css").read_text(encoding="utf-8")
        still, moves = page.split("@media (prefers-reduced-motion: no-preference) {")
        self.assertNotRegex(still, r"transition|animation|scroll-behavior: smooth")
        for time in re.findall(r"([\d.]+)s\b", moves.split("@media")[0]):
            self.assertTrue(.1 <= float(time) <= .4, time)
        for name, part in self.parts.items():
            style = part.get("style", "")
            if "animation" in style or "transition" in style:
                self.assertIn("@media (prefers-reduced-motion: no-preference)", style, name)

    def test_text_on_yellow_is_ink_and_letters_are_never_yellow(self):
        """In a style, any color but ink needs ink behind it in the same rule, wherever it is. In an SVG, it can't start on yellow."""
        def look(sets, where):
            for color in re.findall(r"(?<![\w-])color:([^;]+)", sets):
                if color not in ("var(--ink)", "var(--mute)", "inherit"):
                    self.assertRegex(sets, r"background:var\(--(?:ink|dark)\)", "light text with no ink behind it: " + where)
                    self.assertNotIn("yellow", color, "yellow letters: " + where)
        shared = list(rules_in((ROOT / "parts" / "page" / "drawings.css").read_text(encoding="utf-8")))
        for selector, sets, _ in shared:
            look(sets, selector)
        for name, part in self.parts.items():
            if not part["done"]:
                continue
            with self.subTest(entry=name):
                for selector, sets, _ in rules_in(part.get("style", "")):
                    look(sets, selector)
                    if re.search(r"(?<![\w-])fill:", sets):
                        cant_read("a fill in == style ==, on %r" % selector)
                quiet = [(selector.replace(".g-zoom ", ""), sets) for selector, sets, _ in [*shared, *rules_in(part.get("style", ""))]
                         if re.search(r"(?<![\w-])color:var\(--mute\)|--mute:|grid-area:", sets)]
                for drawing, marks in self.yellow(part):
                    self.assertEqual(list(quiet_on_yellow(drawing, marks, quiet)), [], "gray text on yellow: it's --ink")
                    for node in drawing.all():
                        look(tidy(node.attrs.get("style")), node.words())
                    for svg in drawing.all("svg"):
                        found = list(light_on_yellow(svg, any(mark in marks for mark in around(svg))))
                        self.assertEqual(found, [], "light or yellow text on yellow")
                if re.search(r"yellow|<text|class=", part.get("symbols", "")):
                    cant_read("yellow, words or classes in == symbols ==")

    def test_yellow_is_only_in_drawings_and_red_only_where_color_is_the_lesson(self):
        page = "".join((ROOT / "parts" / "page" / name).read_text(encoding="utf-8") for name in ("page.css", "page.html", "icons.html"))
        self.assertNotIn("var(--yellow)", page, "the page's own buttons and headings are never yellow")
        shared = (ROOT / "parts" / "page" / "drawings.css").read_text(encoding="utf-8")
        self.assertNotIn("var(--red)", page + shared, "red has no job of its own")
        for name, part in self.parts.items():
            if "own colors" not in part:
                with self.subTest(entry=name):
                    self.assertNotIn("var(--red)", " ".join(map(str, part.values())), "red is only for where color is the lesson")

    def test_no_words_call_the_mark_red(self):
        for name, part in self.parts.items():
            if "own colors" not in part:  # there, red things are really red
                for key in ("caption", "broken: caption", "followed: caption", "broken: says", "followed: says"):
                    with self.subTest(entry=name, words=key):
                        words = part.get(key, "").replace("House red", "")  # a wine on a menu
                        self.assertNotRegex(words, r"(?i)\bred\b", "the mark is yellow")

    def test_no_word_is_left_from_the_old_look(self):
        self.assertNotRegex(self.page.root.text(), r"(?i)Archivo|The Line 7 guide")

    def test_the_file_stays_small_enough(self):
        self.assertLessEqual((ROOT / "index.html").stat().st_size, MAX_BYTES)

    def test_the_credit_stays(self):
        foot = self.one(self.page.root, "footer")
        self.assertIn("Jon Yablonski", foot.words())
        self.assertIn("We aren’t affiliated", foot.words())
        self.assertIn("Made by Line 7", foot.words())
        self.assertEqual(shown(foot)[:2], ["https://lawsofux.com/", "https://pipdecks.com/products/laws-of-ux"])


if __name__ == "__main__":
    unittest.main()
