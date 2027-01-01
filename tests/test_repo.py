"""What has to stay true of the repo, now that anyone can read and copy it. Standard library only."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class TestRepo(unittest.TestCase):
    def test_the_check_needs_nothing_private_and_a_stranger_cant_misuse_it(self):
        """A public repo can't use an action from a private one, and main is locked behind this check."""
        for path in sorted(p for p in (ROOT / ".github" / "workflows").iterdir() if p.suffix in (".yml", ".yaml")):
            with self.subTest(file=path.name):
                flow = re.sub(r"(?m)(?:^|\s)#.*$", "", path.read_text(encoding="utf-8"))
                uses = re.findall(r"\buses['\"]?\s*:\s*['\"]?([^\s'\"]+)", flow)
                self.assertTrue(uses)
                for action in uses:
                    self.assertRegex(action, r"^actions/[\w-]+@[0-9a-f]{40}$", "only GitHub's own, locked to a full commit")
                self.assertNotRegex(flow, r"pull_request_target|workflow_run|secrets|self-hosted|\$\{\{|: write")
                self.assertIn("\npermissions:\n  contents: read\njobs:", flow)
                self.assertEqual(flow.count("persist-credentials: false"), sum("actions/checkout@" in u for u in uses))
        flow = read(".github/workflows/checks.yml")
        self.assertIn("\n    name: All checks\n", flow, "the lock on main waits for this exact name")
        self.assertIn("\non:\n  pull_request:\npermissions:", flow, "with no types: when a PR opens, gets commits or is reopened")
        self.assertIn("python3 -m unittest discover -s tests", flow)

    def test_the_skill_works_from_its_own_folder(self):
        """People copy skills/ux-check and nothing else, so everything it names has to be in there."""
        skill, tester, script = (read("skills/ux-check/" + name) for name in ("SKILL.md", "tester.md", "measure.js"))
        self.assertRegex(skill, r"\A---\nname: ux-check\ndescription: >-\n", "the name has to match the folder")
        about = " ".join(re.search(r"description: >-\n(.*?)\nlicense: MIT\n", skill, re.S).group(1).split())
        self.assertLessEqual(len(about), 1024, "the most a skill's description can be")
        self.assertLessEqual(len(re.search(r"compatibility: (.*)", skill).group(1)), 500)
        folder = {p.name for p in (ROOT / "skills" / "ux-check").iterdir()}
        self.assertEqual(folder, {"SKILL.md", "tester.md", "measure.js", "guide.md", "LICENSE"})
        named = set(re.findall(r"`([\w-]+\.(?:md|js))`", skill + tester)) - {"DESIGN.md"}
        self.assertLessEqual(named, folder)
        names = set(re.findall(r"(?m)^#### U[IX] \d+\. (.+)$", read("rules/full.md")))
        for rule in re.findall(r"rule: '([^']+)'", script) + re.findall(r"add\('([^']+)'", script):
            self.assertIn(rule, names, "measure.js calls a rule by a name the guide doesn't have")
        half, rules = re.search(r"## UI: (.*?)\n## UX: ", read("rules/full.md"), re.S), "has %s rules"
        self.assertIn("The UI half " + rules % len(re.findall(r"(?m)^#### ", half.group(1))), tester)
        for law in re.search(r"over time: (.*?)\.\n", tester, re.S).group(1).replace(" and ", ", ").split(", "):
            self.assertIn(law.replace("'", "’"), names)

    def test_windows_line_endings_never_get_in(self):
        """Git on Windows can change every line ending, and then the built files look out of date."""
        self.assertIn("* text=auto eol=lf", read(".gitattributes").splitlines())

    def test_the_licenses_are_there_and_inside_the_page(self):
        license, fonts, page = read("LICENSE"), read("FONTS.txt"), read("index.html")
        self.assertTrue(license.startswith("MIT License\n\nCopyright (c) 2026 Line 7 Works\n\nPermission is hereby granted"))
        for notice in ("Copyright 2021 The Overpass Project Authors (https://github.com/RedHatOfficial/Overpass)",
                       "Copyright 2020 The Roboto Serif Project Authors (https://github.com/googlefonts/RobotoSerif)"):
            self.assertIn("\n%s\n" % notice, fonts, "word for word, as in the font's own license file")
        self.assertIn("SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007", fonts)
        self.assertTrue(fonts.endswith("OTHER DEALINGS IN THE FONT SOFTWARE.\n"), "the whole license")
        comments = re.findall(r"<!--(.*?)-->", page, re.S)
        for name, text in (("LICENSE", license), ("FONTS.txt", fonts)):
            self.assertTrue(any(text.strip() in c for c in comments), "%s isn't in the page, which gets copied on its own" % name)
        self.assertLess(page.encode("utf-8").index(b'<meta charset="utf-8">'), 1000, "a browser only looks for it near the top")

    def test_the_readme_tells_a_stranger_what_they_need(self):
        readme = read("README.md")
        links = re.findall(r"\]\(([^)]+)\)", readme)
        for name in ("rules/short.md", "rules/full.md", "skills/ux-check", "LICENSE", "FONTS.txt"):
            self.assertIn(name, links)
        for link in links:
            if not link.startswith("https://"):
                self.assertTrue((ROOT / link).exists(), link)
        for words in ("Jon Yablonski", "Pip Decks", "isn't affiliated"):
            self.assertIn(words, readme)


if __name__ == "__main__":
    unittest.main()
