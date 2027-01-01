# The parts

One file for each entry: `ui/` has the 26 rules, `ux/` the 47 laws and 9 methods. `python3 build.py` puts them together into `index.html`, `rules/short.md` and `rules/full.md`, and puts a copy of the full rules in the skill. Change a part, build, and commit the part with what the build made.

Two people can fill in two entries at the same time: each touches only their own file. Expect a clash in the built files. Don't settle it by hand: keep either side and build again.

- **Order, groups and numbers:** `order.txt`. The page and `rules/full.md` count from it, so no part has its own number.
- **The page round the entries:** `page/`. `page.css` is the page, `drawings.css` the two drawing kits, `icons.html` the shared icons.

## A UI rule
A part starts with a few lines, then sections. `ui/text-big-enough-to-read.html` is a finished one with a number, `ui/color-is-never-the-only-clue.html` one without. Copy the closer one.

```
kind: rule
status: done
name: Buttons a thumb can hit
line: At least <b>44px</b> tall and wide.
number: 44|px
backing: Guideline

== broken: drawing ==
<div class="top">Your order</div>
<div class="tiny spot">Pay $18</div>

== broken: says ==
What the drawing shows, for someone who can't see it.

== broken: caption ==
What to look at, in a sentence or two.

== followed: drawing ==
== followed: says ==
== followed: caption ==
== why ==
== check it ==
== tell your ai ==

== source ==
Words first, saying what the page backs and what's our own. Then the link, or one link to a line.
<a href="https://developer.apple.com/design/human-interface-guidelines/buttons">Buttons on developer.apple.com</a>

== style ==
.tiny { height: 24px; }
```

**To finish one,** fill in every section and change `status: to do` to `status: done`. Until then the page shows a plain row that says it isn't drawn yet, and the test fails. The build stops and names the file if a finished one has a piece missing.

The build's checks catch honest mistakes, such as a typo or a color that isn't a token. They won't stop someone trying to get past them, so a review still reads the part.

- **line** is what a closed row says. The number goes in bold.
- **number** is the huge one across the center line, and it has to be in the bold part of the line. `|` is where the line cuts it: `4.5| to 1`. Without a `|` it sits right on the line and changes color halfway. It sizes itself to fit. No number? Leave the line out.
- **backing** is `Standard`, `Guideline`, `Study` or `Rule of thumb`. The page puts it in front of the source.
- **source** may only link to the pages the test lists for that rule.
- `in short`, `style` and `symbols` can be left out.

## The short version
`rules/short.md`, "Copy the rules" and the button for each half give one line for each entry: its name and "Tell your AI" (a law's "Do this"). Someone reads that line without the row around it.

**A rule's line has to be an order that says what it's about,** with the number in it if there is one. "Crop photos, never stretch them", not "Google's checker fails a photo that's 2px off".
Read the line alone. If it leans on the row, such as "Save it" or "This pair is about...", add a section with words of its own:

```
== in short ==
When people leave something half done, save it, show it first thing next time, and drop them back at the exact spot.
```

It's only used in the short version. The words in the row stay as they are. If the line already makes sense alone, leave the section out. A method doesn't have one, because methods aren't in the short version.

## A drawing
- **It's exactly 288px wide at true size.** 16px is 16px on the screen, at every width. Both screens in a pair are 480px tall unless `== style ==` sets `--h`, such as `--h: 520px;`.
- **Your styles only reach your drawing.** Name classes what you like, except `g-`something, which is the page's. A new `@keyframes` name starts with the file's name.
- **Ready-made:** `top` (a title bar), `row`, `pad`, `field`, `btn`, `btn line`, `art`, `i` (an icon: `<svg class="i"><use href="#cart"/></svg>`), and the marks below.
- **A picture both screens use** goes in `== symbols ==` once, with an id that starts with the file's name, and each drawing places it with `<use>`. Then the two can't differ.
- **Colors are tokens,** such as `var(--ink)`. If color is the lesson, say so at the top: `own colors: a green, because ...`. Only a part with that line can use `var(--red)`. In the same way, `small text: ...` lets a drawing go under 12px. Write text sizes in px, so the build can check them.
- **Showing a screen in gray?** Give that box `background: var(--screen)` as well as the filter, or the color behind it shows through.
- **No real buttons, links, headings or inputs.** It's a picture of a screen, so use `div`, `span`, `b`, `i` and SVG.

**What makes a good pair:** both drawings show the same screen, with the same things in the same places, and only the rule differs.

**What each color is for:** `--ink` is text and buttons, `--screen` the background, `--mute` quiet text, `--edge` the borders of fields and boxes, `--line` and `--soft` thin lines and things that don't matter to the lesson. `--yellow` is the spot, and nothing else.

### Marking the spot
The yellow goes on the exact thing the entry is about, on the same thing in both drawings, and nowhere else. These draw it, ink line included, in both kits. None of them moves or resizes what it's on.

| To mark | Use |
|---|---|
| A thing, with a block | `class="spot"` in a UI rule, `class="y"` in a UX drawing. It works on a box, a `btn`, a `field`, `f` or `opt`, or a shape in an SVG |
| A few words in a line (UX) | `class="hl"` |
| A small square with an icon in it (UX) | `class="sq"` |
| Something that should be there and isn't | `class="miss"`, on a box or a shape in an SVG, the size and place of the thing in the other drawing, or a plain box on its spot if its shape would give the lesson away |
| A thing a block would cover | `class="band"` on it: a yellow frame outside its edge. Leave 7px clear round it |
| A thing a block would cover, in an SVG | The same outline twice, just outside the thing: `style="fill:none;stroke:var(--ink);stroke-width:8"`, then again with `var(--yellow)` and 4 |
| A size or a gap | A bar in the gap or beside the thing, `background: var(--yellow)` with ink lines, at least 8px thick so the yellow shows. In UX, an `<i>` straight inside a `meter` is a measuring bar |

- **Text on yellow is ink.** It is already, unless you set it: never put `color` or `fill` as `var(--screen)`, or `class="lt"`, on yellow.
- **The line is 2px, inside the edge, over any border the thing has.** Where a block touches the frame or shares a line with something, set `outline: 0` in `== style ==` and draw only the sides that need one with `box-shadow: inset`. A block thinner than 8px turns all ink.
- **In an SVG, the class sets the fill and the line,** so a `fill=` on the same shape does nothing. With `fill="var(--yellow)"` in place of the class, add `stroke="var(--ink)" stroke-width="2"`.

## A UX law or method
The same idea, with `kind: law` or `kind: method`. A law has `when it matters`, `broken when` and `do this` in place of the UI rule's three, and no `says`. A method has `what it is`, one `drawing`, its `caption`, and `tips and tricks`, one tip to a line: `<b>Title</b> The tip.`

These drawings are 284px wide (a method's `svg` is 288) and the page enlarges them, so `font-size: 12px` is the floor there too. Their ready-made classes are the ones under `.g-zoom` in `page/drawings.css`: `y` is the spot. In a method, `class="lt"` is light text for a shape filled with ink, never for a yellow one.
