"""Walk the same entry points a skill consumer sees, including copied bundles."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8")


def skills():
    return sorted(p.parent for p in ROOT.glob("*/SKILL.md") if not p.parent.name.startswith("."))


class WorkspaceTests(unittest.TestCase):
    def test_routes_start_at_the_catalog_and_follow_stage_order(self):
        catalog = read(ROOT / "AGENTS.md")
        self.assertLessEqual(len(catalog.splitlines()), 60)
        self.assertTrue(skills())
        for skill in skills():
            with self.subTest(skill=skill.name):
                self.assertIn(f"]({skill.name}/SKILL.md)", catalog)
                entry = read(skill / "SKILL.md")
                self.assertIn("](CONTEXT.md)", entry)
                route = read(skill / "CONTEXT.md")
                stages = sorted(p for p in (skill / "stages").iterdir() if p.is_dir())
                self.assertTrue(stages)
                self.assertIn(f"](stages/{stages[0].name}/CONTEXT.md)", entry)
                self.assertEqual(re.findall(r"^\| \[([0-9]+_[\w-]+)\]", route, re.M),
                                 [p.name for p in stages])
                for index, stage in enumerate(stages):
                    self.assertTrue(stage.name.startswith(f"{index+1:02}_"))
                    contract = read(stage / "CONTEXT.md")
                    self.assertEqual(re.findall(r"^## (.*)$", contract, re.M),
                                     ["Inputs", "Process", "Outputs", "Check"])
                    previous = f"../{stages[index-1].name}/result.md" if index else "request.md"
                    self.assertIn(f"`{previous}`", contract)
                    self.assertIn(f"`{stage.name}/result.md`", contract)
                    self.assertTrue(read(stage / "guide.md").startswith("# "))
                    if index + 1 < len(stages):
                        self.assertIn(f"](../{stages[index+1].name}/CONTEXT.md)", contract)
                    else:
                        self.assertIn("](../../SKILL.md#post-run-observation)", contract)

    def test_new_project_handoff_routes_to_maintenance_instructions(self):
        stages = ROOT / "new-project" / "stages"
        handoff = read(stages / "04_handoff" / "guide.md")
        self.assertIn("](../03_structure/guide.md#keep-icm-current)", handoff)
        setup = read(stages / "03_structure" / "guide.md")
        agreement = setup.split("## Keep ICM current\n", 1)[-1].split("\n## ", 1)[0]
        for term in ("local projects", "by default", "AGENTS.md", "same change",
                     "stage contracts", "impact routes", "indexes", "walk", "no ICM impact"):
            with self.subTest(term=term):
                self.assertIn(term, agreement)

    def test_issue_workflow_routes_writers_publishers_and_reviewers_to_icm_impact(self):
        skill = ROOT / "process-issues"
        guide = skill / "stages/05_verify/guide.md"
        for source in (skill / "SKILL.md", guide, skill / "stages/06_publish/guide.md",
                       skill / "references/independent-review.md"):
            with self.subTest(source=source.name):
                links = re.findall(r"\]\(([^()#]*)#icm-impact\)", read(source))
                self.assertIn(guide, [(source.parent / link).resolve() if link else source
                                      for link in links])
        section = read(guide).split("### ICM impact\n", 1)[1].split("\n### ", 1)[0]
        for term in ("Before editing", "same change", "no impact", "not applicable",
                     "not verified", "PR draft"):
            self.assertIn(term, section)

    def test_local_heading_targets_survive_section_moves(self):
        sources = [ROOT / "AGENTS.md", ROOT / "CONTEXT.md"]
        for skill in skills():
            sources.extend(skill.rglob("*.md"))
        for source in sources:
            for target, anchor in re.findall(r"\]\(([^:#()\s]*)#([^()\s]+)\)", read(source)):
                with self.subTest(source=source.relative_to(ROOT), anchor=anchor):
                    page = source.parent / target if target else source
                    headings = re.findall(r"^#+ (.*)$", read(page), re.M)
                    ids = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                    self.assertIn(anchor, ids)

    def test_installed_routes_resolve_outside_the_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            subprocess.run([sys.executable, "-B", str(ROOT / "scripts/install_skills.py"),
                            "--source", str(ROOT), "--dest", str(dest),
                            "--store", str(Path(tmp) / "store"), "--skills",
                            *(s.name for s in skills())], check=True, stdout=subprocess.PIPE)
            # Resolve the managed link first. A skill loads its versioned sibling helpers.
            for source in skills():
                live = (dest / source.name).resolve(strict=True)
                with self.subTest(skill=source.name):
                    for file in source.rglob("*.md"):
                        copy = live / file.relative_to(source)
                        self.assertEqual(file.read_bytes(), copy.read_bytes())
                        for link in re.findall(r"\]\(([^:#()\s]+)(?:#[^()]*)?\)", read(copy)):
                            target = (copy.parent / link).resolve(strict=True)
                            self.assertTrue(target.is_relative_to(live.parent), link)


if __name__ == "__main__":
    unittest.main()
