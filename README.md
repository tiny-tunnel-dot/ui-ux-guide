# A field guide to UI & UX

See what's wrong with a screen, and know what to tell your AI to fix it. It's for people who have an AI build their app or website. You don't have to be a designer, or read code.

**[Open the guide](https://arcade.line7.works/arcade/ux-laws)** and click a rule to see a screen that breaks it, then the same screen with it followed.

- **UI: does it look right?** 26 rules, most with a number.
- **UX: does it make sense?** 47 laws about how people see, choose and remember, and 9 ways to find out what your customers need.

## Give the rules to your AI

- **[`rules/short.md`](rules/short.md)** is the one to start with. It has one line for each rule and law.
- **[`rules/full.md`](rules/full.md)** has the reasons too, with the sources and the 9 methods. It's numbered like the page, and much longer.

Open one, copy all of it, paste it into a chat with your AI, and type "Follow these from now on." Using a coding tool? Ask it to save them in its instructions file, often called `CLAUDE.md` or `AGENTS.md`.

## Get the skill

`ux-check` has your AI check a page you've already built. A fresh AI tester uses the page, holds it against the 26 rules and 47 laws, apart from four that only show over time, and you get a list of what it breaks: where, why, and a fix for each. It changes nothing, and on a live page it won't press send unless you say so.

**To install it,** paste this into your AI coding tool:

```
Install the skill in the skills/ux-check folder of https://github.com/tiny-tunnel-dot/ui-ux-guide for all my projects. Copy the whole folder, and read it first.
```

If your tool asks whether it may save the files, say yes.

Or download this repo and copy the [`skills/ux-check`](skills/ux-check) folder yourself:

| Tool | Put the folder in |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Another tool | Wherever it keeps skills. Many read `~/.agents/skills/` too |

`~` is your home folder. Folders that start with a dot are hidden: on a Mac, press Command, Shift and the period key in Finder to see them.

It's been tried in Claude Code and Codex, on a Mac. It's the common `SKILL.md` kind, so other tools should be able to use it.

**To use it,** open a new session and ask: "Use ux-check on" and the page's address.

- **It needs a browser your AI can control.** [Playwright's](https://github.com/microsoft/playwright-mcp) is free, and it's the one the measuring script is made for.
- **It checks web pages and web apps,** not phone apps.
- **It takes a few minutes,** longer on a big page. It's one AI's opinion, with measurements where it can take them, so you decide what's worth fixing.
- **To update it,** do the install again.

## Whose ideas these are

The ideas belong to the people credited, here and in the guide. Every entry links to a page where you can read more.

Jon Yablonski collected 30 of the laws at [lawsofux.com](https://lawsofux.com/), and the list of UX ideas also draws on his card deck, [Laws of UX, from Pip Decks](https://pipdecks.com/products/laws-of-ux). This isn't affiliated with him, his site or Pip Decks.

## Free to use

The words, drawings and code here are our own, and they're free. Use them, change them and share them, at work too, under the [MIT license](LICENSE). It asks one thing: if you pass on a copy, or a big part of one, keep the license and its copyright line with it.

The two fonts in the page aren't ours. Overpass and Roboto Serif belong to their own authors and have their own license, the SIL Open Font License 1.1. It's in [`FONTS.txt`](FONTS.txt).

## Change it

- **See your copy:** download the files and open `index.html` in a browser. It works with no internet.
- **Change an entry:** each one is a small file in `parts/`, and [`parts/README.md`](parts/README.md) says how it's written. Then run `python3 build.py`, which makes the page, both rules files and the skill's own copy of the rules.
- **Test it:** `python3 -m unittest discover -s tests -v`

Made by Line 7 Works.
