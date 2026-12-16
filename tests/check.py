"""Offline consistency checks. Python 3.9+, no packages, network, or model calls."""
import hashlib
import json
import re
import statistics
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "breakout"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def read(path):
    return path.read_text(encoding="utf-8")


def content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_dataset(name):
    return json.loads(read(ROOT / "tests" / "evidence" / name))


def recount_replays(short_prompt):
    data = read_dataset("replay-10.json")
    cases = data["cases"]
    require([c["id"] for c in cases] == [f"{i:02d}" for i in range(1, 11)], "Replay IDs")
    require(data["compact"] == short_prompt, "Archived compact prompt differs")
    require(data["compact_sha256"] == content_hash(short_prompt), "Compact prompt digest")
    require(data["skill_sha256"] == content_hash(read(SKILL / "SKILL.md")), "Tested skill digest")
    for case in cases:
        require(len(case["history"]) == 3 and len(case["constraints"]) == 4, "Replay inputs")
        require(set(case["trials"]) == set("ABCD"), "Replay conditions")
    for arm in "ABCD":
        rows = [case["trials"][arm] for case in cases]
        for row in rows:
            scores = row["rubric"]["checks"]
            require(len(scores) == 4 and set(scores) <= {0, 1}, "Delivery rubric")
            require(row["ready"] is all(scores), "First-pass classification")
            require(("repair" in row) == (not row["ready"]), "Repair data")
            for step in ("diagnosis", "delivery"):
                answer = row[step]
                require(answer["text"].strip() and answer["duration_ms"] > 0, "Empty result")
        expected = data["summary"][arm]
        costs = [row["delivery"]["output_tokens_cumulative"] for row in rows]
        seconds = statistics.median(row["diagnosis"]["duration_ms"] +
                                    row["delivery"]["duration_ms"] for row in rows) / 1000
        actual = dict(
            pairs=len(rows), first_pass=sum(row["ready"] for row in rows),
            checks=sum(sum(row["rubric"]["checks"]) for row in rows),
            diagnosis=sum(row["rubric"]["decision"] for row in rows),
            counter=sum(row["rubric"]["counter"] for row in rows),
            repairs=sum("repair" in row for row in rows),
            uncorrected=sum("repair" in row and not all(row["repair_rubric"]["checks"]) for row in rows),
            median_seconds=round(seconds, 3), mean_generated_tokens=round(statistics.mean(costs), 1),
            first_over_320=sum(len(row["diagnosis"]["text"].replace("\n", "")) > 320 for row in rows),
            full_output=sum(costs), extra_messages=sum(row["delivery"]["agent_messages"] > 1 for row in rows),
        )
        require(actual == expected, f"Recomputed replay summary differs for {arm}")
    return 4 * len(cases)


def recount_open_cases():
    data = read_dataset("open-3.json")
    replay = read_dataset("replay-10.json")
    cases = data["cases"]
    require([c["id"] for c in cases] == ["11", "12", "13"], "Open-case IDs")
    for key in ("model", "skill_sha256", "compact_sha256"):
        require(data[key] == replay[key], f"Trial identity: {key}")
    for arm in "ABCD":
        rows = [case["trials"][arm] for case in cases]
        for case, row in zip(cases, rows):
            checks = row["rubric"]["checks"]
            require(len(checks) == 5 and set(checks) <= {0, 1}, "Open rubric")
            require(len(row["diagnosis"]) == row["judgment_length"], "Diagnosis length")
            before = row["delivery"]
            after = row["edit"]
            exact = (len(before.splitlines()) == len(after.splitlines()) == 3
                     and before.splitlines()[0].rstrip() == case["from"]
                     and after == before.replace(case["from"], case["to"], 1))
            require(exact == bool(checks[-1]), f"Title-only edit: {case['id']} {arm}")
        totals = [sum(r["rubric"]["checks"][j] for r in rows) for j in range(5)]
        calculated = dict(
            counts=totals,
            median_raw_chars=statistics.median(r["judgment_length"] for r in rows),
            median_seconds=round(statistics.median(sum(r["duration_ms"]) for r in rows) / 1000, 2),
            mean_output_tokens=round(statistics.mean(r["output_tokens_cumulative"] for r in rows), 1),
        )
        require(calculated == data["summary"][arm], f"Open totals: {arm}")
    quick = data["quick_check"]
    require(quick["message"] in read(ROOT / "README.zh-CN.md"), "Quick-start wording")
    require(len(quick["runs"]) == len(cases), "Quick-start count")
    for case, run in zip(cases, quick["runs"]):
        require(run["id"] == case["id"] and len(run["first"]) == run["first_chars"], "Quick case")
        require(run["before"].replace(case["from"], case["to"], 1) == run["after"] and run["exact"],
                "Quick title change")
    require(statistics.median(r["first_chars"] for r in quick["runs"]) == quick["median_raw_chars"],
            "Quick median")
    return 4 * len(cases), len(quick["runs"])


def check_links():
    count = 0
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        doc = read(file)
        require(doc.count("```") % 2 == 0, f"Unclosed fence in {file}")
        body = re.sub(r"```.*?```", "", doc, flags=re.S)
        for href in re.findall(r"\]\(([^()\s]+)\)", body):
            if href.startswith("https://"):
                continue
            path, _, anchor = unquote(href).partition("#")
            target = (file.parent / path).resolve() if path else file
            require(target.is_relative_to(ROOT) and target.exists(), f"{file.name} -> {href}")
            if anchor:
                require(f'name="{anchor}"' in read(target), f"{file.name} -> {href}")
            count += 1
    return count


def check_demo():
    site = ROOT / "docs"
    for filename in ("experience.js", "contours.js", "experience.css", "icon.svg",
                     "dm-sans.woff2", "OFL.txt", ".nojekyll"):
        require((site / filename).is_file(), f"Missing demo file: {filename}")
    cases = read(site / "cases.js").split("const CASES = ", 1)
    require(len(cases) == 2, "Missing demo cases")
    pairs = json.loads(cases[1].strip().rstrip(";"))
    source = read(ROOT / "tests" / "replay.md")
    replies = re.findall(r"^> (.+)$", source, flags=re.M)[:6]
    require([r for pair in pairs for r in pair["zh"]["drafts"]] == replies, "Demo reply drift")
    labels = re.findall(r"^\| (?:开幕图|看板|展示架) \| [XY] \| ([XY]) \|", source, flags=re.M)
    require(len(labels) == 3 and ["XY"[pair["skill"]] for pair in pairs] == labels, "Demo attribution")
    for lang, page, guide in (("en", "index.html", "README.md"), ("zh", "zh.html", "README.zh-CN.md")):
        doc = read(site / page)
        address = re.search(r'<link rel="canonical" href="([^"]+)">', doc)
        require(address and f"]({address.group(1)})" in read(ROOT / guide), f"{lang}: demo link")
        picture = f"share-{lang}.png"
        require(picture in doc and (site / picture).is_file(), f"{lang}: share card")
        for pair in pairs:
            answers = pair[lang]["drafts"]
            marks = pair[lang]["highlights"]
            require(len(answers) == len(marks) == 2 and all(m and m in r for m, r in zip(marks, answers)),
                    f"{lang}: demo highlights")


def check():
    check_demo()
    files = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()}
    required = {"SKILL.md", "agents/openai.yaml", "assets/icon.svg",
                "references/external-review.md", "references/independent-review.md"}
    require(files == required, f"Unexpected skill layout: {sorted(files ^ required)}")
    require(not any(p.is_symlink() for p in SKILL.rglob("*")), "Do not copy symlinks")
    images = {
        "cover.png": (1600, 540), "cover-zh.png": (1600, 540),
        "paths-en.png": (1500, 328), "paths-zh.png": (1500, 328),
        "release.png": (1600, 448), "social.png": (1280, 640), "coda.png": (1600, 172),
        "replay-zh.gif": (1200, 546), "replay-en.gif": (1200, 546),
    }
    for image, expected in images.items():
        data = (ROOT / "assets" / image).read_bytes()
        if image.endswith(".gif"):
            require(data.startswith(b"GIF89a"), f"GIF header: {image}")
            dims = tuple(int.from_bytes(data[i:i + 2], "little") for i in (6, 8))
        else:
            require(data.startswith(b"\x89PNG\r\n\x1a\n"), f"PNG header: {image}")
            dims = tuple(int.from_bytes(data[i:i + 4], "big") for i in (16, 20))
        require(dims == expected, f"Dimensions: {image}")
        if image == "social.png":
            require(len(data) < 1_000_000, "Social preview size")
    skill = read(SKILL / "SKILL.md")
    header, body = skill.split("\n---\n", 1)
    require(header.startswith("---\nname: breakout\n") and "\ndescription:" in header, "Frontmatter")
    meta = read(SKILL / "agents/openai.yaml")
    require(re.search(r"(?m)^  allow_implicit_invocation: false$", meta), "Explicit invocation")
    require("  products:" not in meta, "Recheck Codex interface compatibility before adding products")
    for size in ("small", "large"):
        require(f'  icon_{size}: "assets/icon.svg"' in meta, f"Icon reference: {size}")
    require('  brand_color: "#FF592E"' in meta and "$breakout" in meta, "Color and prompt")
    require(ET.parse(SKILL / "assets/icon.svg").getroot().tag.endswith("}svg"), "SVG root")
    for name in ("independent-review", "external-review"):
        require(f"(references/{name}.md)" in body, f"Missing reference: {name}")
    guides = {"en": "README.md", "zh": "README.zh-CN.md"}
    for lang, guide in guides.items():
        md = read(ROOT / guide)
        other = guides["en" if lang == "zh" else "zh"]
        require(f"]({other})" in md.splitlines()[2], f"{lang}: language switch")
        require("](LICENSE)" in md and "2026 GAOGAO" in md and "MIT" in md, f"{lang}: license")
        require(md.count("<details>") == md.count("</details>") >= 2, f"{lang}: disclosures")
        form = "02-report-zh.yml" if lang == "zh" else "01-report.yml"
        require(f"issues/new?template={form}" in md and (ROOT / ".github" / "ISSUE_TEMPLATE" / form).is_file(),
                f"{lang}: feedback form")
        for download in ("breakout-v0.1.0-alpha.1-skill.zip", "SHA256SUMS.txt"):
            require(f"/releases/download/v0.1.0-alpha.1/{download})" in md, f"{lang}: {download}")
        blocks = re.findall(r"```text\n(.*?)\n```", md, re.S)
        require(len(blocks) == 1, f"{lang}: expected one copy block")
        for host in ("agents", "claude", "opencode"):
            require(f".{host}/skills/breakout/SKILL.md" in md, f"{lang}: {host} path")
        for marker in ("@breakout", "/breakout", "$breakout", "disable-model-invocation: true"):
            require(marker in md, f"{lang}: check activation instructions: {marker}")
        cover = "cover-zh.png" if lang == "zh" else "cover.png"
        for asset in (cover, f"paths-{lang}.png", f"replay-{lang}.gif", "coda.png"):
            require(f"(assets/{asset})" in md, f"{lang}: {asset}")
        ending = md.split('name="final-release"')[-1]
        if lang == "zh":
            require("今天，我们删除了最后一条指令。" in ending and "使命完成了" in ending
                    and "Final Release" not in md, "Chinese final letter")
        else:
            require("Today, we removed the last instruction." in ending and "Breakout is complete." in ending,
                    "English final letter")
        shared = ["先列三路都要兑现的要求", "等用户回复再推荐", "跳过加人和外评", "未确认落实的修改仍列为待办"]
        if lang == "zh":
            count = recount_replays(blocks[0])
            for line in shared:
                require(line in blocks[0] and line in body, f"Review the short prompt: {line}")
        else:
            for line in ["wait for my reply", "closes delegation", "requirements shared by all three paths", "pending until confirmed"]:
                require(line in blocks[0], f"Review the English prompt: {line}")
    require(read(ROOT / "LICENSE").startswith("MIT License\n\nCopyright (c) 2026 GAOGAO\n"), "MIT")
    open_cases, quick = recount_open_cases()
    print(f"PASS | {len(files)} skill files | 2 guides | {check_links()} local links | MIT")
    print(f"PASS | {count} replays | {open_cases} open decisions | {quick} quick starts")
    print("PASS | 3 interactive pairs | 6 original replies | 2 localized pages")
    print("Checks saved results only. No new model runs or independent semantic grading.")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ET.ParseError, ValueError, KeyError, TypeError) as exc:
        print("FAIL |", exc, file=sys.stderr)
        sys.exit(1)
