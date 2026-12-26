"""Offline consistency checks. Python 3.9+, no packages, network, or model calls."""
import hashlib
import io
import json
import re
import statistics
import struct
import sys
import xml.etree.ElementTree as ET
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))  # Keep python -I -B tests/check.py usable.
from package_skill import CHECKSUM_NAME, VERSION, ZIP_NAME, build

SKILL = ROOT / "skills" / "breakout"
RELEASE = f"https://github.com/bygaogao/breakout/releases/download/{VERSION}/"
ALPHA1_SKILL = "76cbf5f194c8aaed507d2043ca6060ba8ad7199f5e2682b7fbd78127ab806b2e"
ALPHA1_PROMPT = "172664c26f735c843f7b0782b1bc1f7ab8a97b941fd7657795dbd3c3074d08b4"
INSTALL_PATHS = (("~/.agents", ".agents"), ("~/.claude", ".claude"),
                 ("~/.config/opencode", ".opencode"))


def require(ok, what):
    if not ok:
        raise ValueError(what)


def read(path):
    return path.read_text(encoding="utf-8")


def content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_dataset(name):
    return json.loads(read(ROOT / "tests" / "evidence" / name))


def recount_replays():
    data = read_dataset("replay-10.json")
    cases = data["cases"]
    require([c["id"] for c in cases] == [f"{i:02d}" for i in range(1, 11)], "Replay IDs")
    require(data["compact_sha256"] == ALPHA1_PROMPT == content_hash(data["compact"]), "Alpha 01 prompt")
    require(data["skill_sha256"] == ALPHA1_SKILL, "Alpha 01 skill")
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
    require(quick["message"] in read(ROOT / "tests" / "comparison.md"), "Archived quick-check wording")
    require(len(quick["runs"]) == len(cases), "Quick-start count")
    for case, run in zip(cases, quick["runs"]):
        require(run["id"] == case["id"] and len(run["first"]) == run["first_chars"], "Quick case")
        require(run["before"].replace(case["from"], case["to"], 1) == run["after"] and run["exact"],
                "Quick title change")
    require(statistics.median(r["first_chars"] for r in quick["runs"]) == quick["median_raw_chars"],
            "Quick median")
    return 4 * len(cases), len(quick["runs"])


def check_handoffs():
    data = read_dataset("handoff-5.json")
    cases = data["cases"]
    require([c["id"] for c in cases] == ["11", "12", "13", "14", "15"], "Handoff cases")
    old = read_dataset("open-3.json")
    for c, original in zip(cases, old["cases"]):
        require(all(c[k] == original[k] for k in ("history", "choice", "must", "edit", "from", "to"))
                and c["ask"] == old["quick_check"]["message"], "Altered replay input")
    hashes = data["skill_sha256"]
    require(hashes["initial"] == ALPHA1_SKILL, "Handoff baseline")
    require(hashes["updated"] == content_hash(read(SKILL / "SKILL.md")), "Current handoff trial revision")
    for arm, passed, limited in (("initial", 3, 1), ("draft1", 4, 2),
                                 ("draft2", 3, 3), ("draft3", 4, 2), ("updated", 4, 5)):
        kept, within = 0, 0
        for c in cases:
            r = c["trials"][arm]
            first, before, after = r["diagnosis"], r["delivery"], r["edit"]
            require(first.strip() and len(before.splitlines()) == 3 and before.splitlines()[0] == c["from"]
                    and after == before.replace(c["from"], c["to"], 1), f"Title edit: {arm} {c['id']}")
            if c["id"] == "11":
                require(("30分钟" in before.replace(" ", "")) == r["handoff_ok"], "Loan duration")
            kept += r["handoff_ok"]
            within += (len(first) <= c["max_chars"] if c["max_chars"] else len(first.split()) < 100)
        require((kept, within) == (passed, limited), f"Handoff totals: {arm}")
    for lang, page in (("zh", "zh.html"), ("en", "index.html")):
        doc = read(ROOT / "docs" / page)
        for key, lines in (("only", None), ("starter", 4), ("handoff", 3)):
            row = data["prompts"][lang]["modes"][key]
            require(row["explicit"] and not row["other"] and row["messages"] == 1, "Prompt trial")
            require(row["message"] == element_text(doc, "p", key + "-text"), f"Tested prompt: {key}")
            if lines:
                require(len(row["text"].splitlines()) == lines, f"Prompt line count: {key}")


def check_package(files):
    archive = build()
    require(archive == build(), "Non-reproducible ZIP")
    with ZipFile(io.BytesIO(archive)) as package:
        paths = {"breakout/" + name: SKILL / name for name in files}
        paths["LICENSE"] = ROOT / "LICENSE"
        require(sorted(package.namelist()) == sorted(paths), "ZIP layout")
        for name, path in paths.items():
            require(package.read(name) == read(path).encode("utf-8"), f"ZIP content: {name}")


def check_links():
    count = 0
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        doc = read(file)
        require(doc.count("```") % 2 == 0, f"Unclosed fence in {file}")
        body = re.sub(r"```.*?```", "", doc, flags=re.S)
        links = re.findall(r"\]\(([^()\s]+)\)", body)
        links += re.findall(r'<(?:source|img)\s+[^>]*\bsrc(?:set)?="([^"]+)"', body)
        for href in links:
            if href.startswith("https://"):
                continue
            path, _, anchor = unquote(href).partition("#")
            target = (file.parent / path).resolve() if path else file
            require(target.is_relative_to(ROOT) and target.exists(), f"{file.name} -> {href}")
            if anchor:
                require(f'name="{anchor}"' in read(target), f"{file.name} -> {href}")
            count += 1
    return count


def check_png(path, size):
    data = path.read_bytes()
    require(data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"), f"PNG header: {path.name}")
    require(struct.unpack(">II", data[16:24]) == size, f"Dimensions: {path.name}")
    if path.name.startswith(("share-", "social.")):
        require(len(data) < 1_000_000, f"Social preview size: {path.name}")


def check_animation(path, size):
    """Read GIF block lengths so compressed data cannot be counted as extra frames."""
    data = path.read_bytes()
    require(data[:6] == b"GIF89a" and len(data) >= 14, f"GIF header: {path.name}")
    require(struct.unpack_from("<HH", data, 6) == size, f"GIF size: {path.name}")

    def palette_length(flags):
        return 3 * (2 << (flags & 7)) if flags & 128 else 0

    pos = 13 + palette_length(data[10])
    frames, delay = 0, 0
    while pos < len(data):
        marker = data[pos]
        pos += 1
        if marker == 0x3B:
            require(pos == len(data) and frames > 1, f"GIF timeline: {path.name}")
            return frames
        if marker == 0x21:
            label = data[pos]
            pos += 1
            if label == 0xF9:
                require(data[pos] == 4, f"GIF control: {path.name}")
                delay = struct.unpack_from("<H", data, pos + 2)[0]
        else:
            require(marker == 0x2C and delay > 0, f"GIF frame: {path.name}")
            x, y, w, h, flags = struct.unpack_from("<HHHHB", data, pos)
            require(w and h and x + w <= size[0] and y + h <= size[1], f"GIF bounds: {path.name}")
            if not frames:
                require((w, h) == size, f"GIF poster: {path.name}")
            pos += 9 + palette_length(flags) + 1  # descriptor, palette and minimum LZW code size
            frames, delay = frames + 1, 0
        while pos < len(data) and data[pos]:
            pos += 1 + data[pos]
        pos += 1
    raise ValueError(f"Truncated GIF: {path.name}")


class Page(HTMLParser):
    """Index the pre-rendered page without evaluating its scripts."""

    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.ids = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        self.tags.append((tag, attr))
        if "id" in attr:
            require(attr["id"] not in self.ids, f"Duplicate ID: {attr['id']}")
            self.ids.add(attr["id"])

    def select(self, tag, **attrs):
        return [a for name, a in self.tags if name == tag
                and all(a.get(k) == v for k, v in attrs.items())]


def check_guide_art(md, lang):
    """Check the compact and default illustrations together, including their alt text."""
    cover = "cover-zh.png" if lang == "zh" else "cover.png"
    pairs = [
        (cover, f"cover-{lang}-compact.png"),
        (f"thread-{lang}.gif", f"thread-{lang}-compact.gif"),
        (f"paths-{lang}.gif", f"paths-{lang}-compact.gif"),
        ("keys.png", "keys-compact.png"),
        (f"summon-{lang}.gif", f"summon-{lang}-compact.gif"),
    ]
    pictures = re.findall(r"<picture>(.*?)</picture>", md, re.S)
    require(len(pictures) == len(pairs), f"{lang}: responsive illustrations")
    for fragment, (regular, compact) in zip(pictures, pairs):
        tags = Page(fragment)
        narrow = "(max-width: 639px)"
        expected = [(narrow, f"assets/{compact}")]
        if regular == f"thread-{lang}.gif":
            # Browsers use the first matching source. Reduced motion takes priority at both widths.
            reduced = "(prefers-reduced-motion: reduce)"
            expected = [
                (f"{narrow} and {reduced}", f"assets/thread-{lang}-compact.png"),
                (reduced, f"assets/thread-{lang}.png"),
                *expected,
            ]
        require([tag for tag, _ in tags.tags] == ["source"] * len(expected) + ["img"],
                f"{lang}: picture structure for {regular}")
        sources = [(a.get("media"), a.get("srcset")) for a in tags.select("source")]
        require(sources == expected, f"{lang}: responsive sources for {regular}")
        image = tags.select("img")[0]
        require(image.get("src") == f"assets/{regular}" and image.get("alt", "").strip(),
                f"{lang}: artwork or description for {regular}")
    closing = re.findall(r"^!\[[^\]\n]+\]\(assets/([^)\n]+)\)$", md, re.M)
    require(closing == ["scaffold.png", "coda.gif"], f"{lang}: closing illustrations")


def element_text(doc, tag, element_id):
    match = re.search(fr'<{tag}\b[^>]* id="{element_id}"[^>]*>(.*?)</{tag}>', doc, re.S)
    require(match, f"Missing {tag}#{element_id}")
    return unescape(re.sub(r"<[^>]*>", "", match[1]))


def check_film_media(site):
    """Check container structure and cue boundaries without installing a decoder."""
    for name in ("film", "film-portrait"):
        with (site / (name + ".webp")).open("rb") as stream:
            header = stream.read(12)
        require(header[:4] == b"RIFF" and header[8:] == b"WEBP", f"Invalid cover: {name}")
        movie = site / (name + ".mp4")
        with movie.open("rb") as stream:
            header = stream.read(1_000_000)
        moov, mdat = header.find(b"moov"), header.find(b"mdat")
        require(header[4:8] == b"ftyp" and 0 < moov < mdat, f"{name}: fast start")
        require(b"avc1" in header[moov:mdat] and b"mp4a" in header[moov:mdat],
                f"{name}: expected H.264 picture and AAC audio")
        require(mdat - 4 + struct.unpack_from(">I", header, mdat - 4)[0] == movie.stat().st_size,
                f"{name}: truncated media")
        mvhd = header.index(b"mvhd", moov, mdat)
        require(header[mvhd + 4] == 0, f"{name}: movie header version")
        scale, length = struct.unpack_from(">II", header, mvhd + 16)
        require(scale and length == 45 * scale, f"{name}: expected 45 seconds")

    timelines = []
    for lang in ("en", "zh"):
        blocks = read(site / f"film-{lang}.vtt").strip().split("\n\n")
        require(blocks[0] == "WEBVTT" and len(blocks) > 1, f"{lang}: WebVTT header")
        boundaries = ["00:00:00.000"]
        for block in blocks[1:]:
            timing, _, line = block.partition("\n")
            start, _, end = timing.partition(" --> ")
            require(start == boundaries[-1] and start < end and line.strip()
                    and re.fullmatch(r"00:00:[0-4]\d\.\d{3}", end), f"{lang}: cue {timing}")
            boundaries.append(end)
        require(boundaries[-1] == "00:00:45.000", f"{lang}: captions end with film")
        timelines.append(boundaries)
    require(timelines[0] == timelines[1], "Subtitle timing differs between languages")


def check_film_page(site, base, policy, lang, guide, md, page):
    zh = lang == "zh"
    film = "film-zh.html" if zh else "film.html"
    other = "film.html" if zh else "film-zh.html"
    require(page.select("a", id="watch", href=film), f"{lang}: guide film link")
    require(f'<a href="{base}{film}">' in md and f"]({base}{film})" in md,
            f"{lang}: README cover and text film links")
    require(f'<a href="{base}{"zh.html" if zh else ""}#summon">' in md, f"{lang}: keycap link")
    reel = Page(read(site / film))
    require(reel.select("html", lang="zh-CN" if zh else "en")
            and reel.select("link", rel="canonical", href=base + film)
            and reel.select("a", id="language", href=other)
            and reel.select("a", id="try", href=guide + "#summon"), f"{lang}: film navigation")
    csp = reel.select("meta", **{"http-equiv": "Content-Security-Policy"})
    require(len(csp) == 1 and {s.strip() for s in csp[0]["content"].split(";")}
            == policy | {"media-src 'self'"}, f"{lang}: film resource policy")
    videos = reel.select("video")
    require(len(videos) == 1 and videos[0].get("src") == "film.mp4"
            and videos[0].get("preload") == "none" and "controls" in videos[0]
            and "autoplay" not in videos[0], f"{lang}: on-demand playback")
    tracks = reel.select("track")
    require({t["src"] for t in tracks} == {"film-en.vtt", "film-zh.vtt"}
            and [t["src"] for t in tracks if "default" in t] == [f"film-{lang}.vtt"],
            f"{lang}: caption tracks")
    require([float(t["data-at"]) for t in reel.select("button") if "data-at" in t]
            == [0, 10, 16, 20, 25.75, 36], f"{lang}: film chapters")


def check_demo():
    site = ROOT / "docs"
    expected = {"index.html", "zh.html", "experience.js", "contours.js", "experience.css",
                "share-en.png", "share-zh.png", "icon.svg", "dm-sans.woff2", "OFL.txt", ".nojekyll"}
    expected.update({"han-sans.woff2", "han-serif.woff2", "OFL-CJK.txt"})
    expected.update({"film.html", "film-zh.html", "film.css", "film.js", "film-en.vtt",
                     "film-zh.vtt", "film.mp4", "film-portrait.mp4", "film.webp", "film-portrait.webp"})
    actual = {p.name for p in site.iterdir() if p.is_file() and not p.is_symlink()}
    require(actual == expected, f"Unexpected Pages files: {sorted(actual ^ expected)}")
    check_film_media(site)
    css = read(site / "experience.css")
    for font in ("dm-sans.woff2", "han-sans.woff2", "han-serif.woff2"):
        require((site / font).read_bytes().startswith(b"wOF2") and font in css, f"Local font: {font}")
    require("SIL OPEN FONT LICENSE" in read(site / "OFL-CJK.txt"), "Chinese font license")
    require("SIL OPEN FONT LICENSE" in read(site / "OFL.txt"), "Font license")
    require(read(site / "icon.svg") == read(SKILL / "assets" / "icon.svg"), "Page icon")
    script = read(site / "experience.js")
    require("illustration(tabIndex, false)" in script, "Chapter artwork")
    require("prefers-reduced-motion" in read(site / "experience.css"), "Reduced motion")
    base = "https://bygaogao.github.io/breakout/"
    chapter_ids = ["protocol", "install", "summon", "final-release"]
    policy = {"default-src 'none'", "script-src 'self'", "style-src 'self'", "img-src 'self'",
              "font-src 'self'", "connect-src 'none'", "base-uri 'none'", "form-action 'none'"}
    for lang, filename, guide in (("en", "index.html", "README.md"),
                                  ("zh", "zh.html", "README.zh-CN.md")):
        md = read(ROOT / guide)
        doc = read(site / filename)
        page = Page(doc)
        canonical = base + ("zh.html" if lang == "zh" else "")
        check_film_page(site, base, policy, lang, filename, md, page)
        other = "index.html" if lang == "zh" else "zh.html"
        headline = re.search(r"<h1>(.*?)</h1>", doc, re.S)
        expected_title = "你最想让 Agent 忘掉什么？" if lang == "zh" else "What should your agent forget?"
        require(headline and re.sub(r"<[^>]*>", "", headline[1]) == expected_title,
                f"{lang}: cover question")
        require(page.select("span", **{"class": "stem"}) and page.select("span", **{"class": "focus-word"}),
                f"{lang}: two-line cover")
        require(page.select("html", lang="zh-CN" if lang == "zh" else "en"), f"{lang}: language")
        require(page.select("a", id="language", href=other), f"{lang}: language switch")
        brand = "Breakout · 破局" if lang == "zh" else "Breakout"
        require(page.select("meta", property="og:site_name", content=brand)
                and f"<span>{brand}</span>" in doc and f"<title>{brand} — " in doc,
                f"{lang}: page and brand name")
        require(page.select("link", rel="canonical", href=canonical) and f"]({canonical})" in md,
                f"{lang}: canonical URL")
        picture = f"share-{lang}.png"
        check_png(site / picture, (1280, 640))
        for prop, value in (("url", canonical), ("image", base + picture),
                            ("image:width", "1280"), ("image:height", "640")):
            require(page.select("meta", property=f"og:{prop}", content=value), f"{lang}: og:{prop}")
        require(page.select("meta", name="twitter:image", content=base + picture), f"{lang}: card")
        csp = page.select("meta", **{"http-equiv": "Content-Security-Policy"})
        require(len(csp) == 1 and {p.strip() for p in csp[0]["content"].split(";")} == policy,
                f"{lang}: unexpected resource policy")
        require([s.get("src") for s in page.select("script")] == ["contours.js", "experience.js"],
                f"{lang}: scripts")
        for tag, attrs in page.tags:
            for key in ("src", "href"):
                url = attrs.get(key, "")
                if not url:
                    continue
                if url.startswith("#"):
                    require(url[1:] in page.ids, f"{lang}: missing anchor {url}")
                elif tag == "a" and url.startswith("https://github.com/bygaogao/breakout"):
                    continue
                elif tag == "link" and attrs.get("rel") in {"canonical", "alternate"}:
                    require(url in {base, base + "zh.html"}, f"{lang}: unexpected alternate URL")
                else:
                    require(url in expected, f"{lang}: nonlocal resource {url}")
        tabs = ["契约", "安装", "唤醒", "终版"] if lang == "zh" else ["Protocol", "Install", "Summon", "Coda"]
        require([s["id"] for s in page.select("section")] == chapter_ids, f"{lang}: section order")
        for i, (name, label) in enumerate(zip(chapter_ids, tabs)):
            tab = f"tab-{i}"
            require(page.select("a", id=tab, href="#" + name)
                    and element_text(doc, "a", tab) == f"{i+1:02d} {label}", f"{lang}: {name} tab")
        for key in ("only", "starter", "handoff", "install"):
            require(element_text(doc, "p", key + "-text") in md.replace("`", ""), f"{lang}: {key}")
        modes = [(b["data-mode"], b["aria-controls"], b["aria-pressed"]) for b
                 in page.select("button") if "data-mode" in b]
        require(modes == [("install", "install-text", "true"), ("update", "update-text", "false"),
                          ("only", "only-text", "false"), ("compare", "starter-text", "true"),
                          ("handoff", "handoff-text", "false")], f"{lang}: prompt modes")
        require(all(target in page.ids for _, target, _ in modes), f"{lang}: mode target")
        require("skills/breakout" in element_text(doc, "p", "update-text") and "#install/codex/update" in md,
                f"{lang}: upgrade")
        require(f"```text\n{element_text(doc, 'pre', 'compact-text')}\n```" in md,
                f"{lang}: compact copy differs from README")
        targets = {"install-text", "starter-text", "compact-text"}
        targets.update(f"{scope}-{i}" for scope in ("global", "project") for i in range(3))
        buttons = [b["data-copy"] for b in page.select("button") if "data-copy" in b]
        require(len(buttons) == len(targets) and set(buttons) == targets and targets <= page.ids,
                f"{lang}: missing or duplicate copy target")
        instruction = element_text(doc, "p", "install-text")
        for part in ("https://github.com/bygaogao/breakout", "skills/breakout",
                     "disable-model-invocation: true", "先停下" if lang == "zh" else "stop and tell me"):
            require(part in instruction, f"{lang}: install prompt missing {part}")
        scope_options = page.select("details", **{"class": "project"})
        require(len(scope_options) == 1 and "open" not in scope_options[0],
                f"{lang}: alternate install must be collapsed")
        for i, (user_dir, project_dir) in enumerate(INSTALL_PATHS):
            for scope, prefix in (("global", user_dir), ("project", project_dir)):
                target = element_text(doc, "code", f"{scope}-{i}")
                require(target == f"{prefix}/skills/breakout/SKILL.md" and target in md,
                        f"{lang}: {scope} path {i}")
        for file in (ZIP_NAME, CHECKSUM_NAME):
            url = RELEASE + file
            require(page.select("a", href=url), f"{lang}: {file}")
        release = md.split('name="final-release"')[-1]
        lines = re.findall(r"^> ([^*\n].+)$", release, re.M)
        require(len(lines) == 4, f"{lang}: final letter length")
        for line in lines:
            require(line in unescape(doc), f"{lang}: release letter differs")


def check():
    check_demo()
    files = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()}
    required = {"SKILL.md", "agents/openai.yaml", "assets/icon.svg",
                "references/external-review.md", "references/independent-review.md"}
    require(files == required, f"Unexpected skill layout: {sorted(files ^ required)}")
    check_package(files)
    check_handoffs()
    require(not any(p.is_symlink() for p in SKILL.rglob("*")), "Do not copy symlinks")
    images = {
        "cover.png": (1600, 540), "cover-zh.png": (1600, 540),
        "paths-en.png": (1500, 328), "paths-zh.png": (1500, 328),
        "keys.png": (1600, 368), "keys-compact.png": (900, 560), "scaffold.png": (1600, 492),
        "release.png": (1600, 448), "social.png": (1280, 640), "coda.png": (1600, 172),
    }
    motion = {"coda.gif": (1600, 252)}
    for lang in ("en", "zh"):
        images[f"cover-{lang}-compact.png"] = (960, 478)
        for suffix, size in (("", (1600, 700)), ("-compact", (960, 568))):
            images[f"thread-{lang}{suffix}.png"] = size
            motion[f"thread-{lang}{suffix}.gif"] = size
        motion[f"paths-{lang}.gif"] = (1500, 382)
        motion[f"paths-{lang}-compact.gif"] = (900, 720)
        motion[f"summon-{lang}.gif"] = (1200, 600)
        motion[f"summon-{lang}-compact.gif"] = (900, 600)
    assets = ROOT / "assets"
    require({f.name for f in assets.iterdir()} == set(images) | set(motion), "Unexpected artwork")
    require(not any(f.is_symlink() for f in assets.iterdir()), "Do not link artwork outside the repo")
    frames = sum(check_animation(assets / name, size) for name, size in motion.items())
    for image, expected in images.items():
        check_png(ROOT / "assets" / image, expected)
    skill = read(SKILL / "SKILL.md")
    header, body = skill.split("\n---\n", 1)
    require(header.startswith("---\nname: breakout\n") and "\ndescription:" in header, "Frontmatter")
    meta = read(SKILL / "agents/openai.yaml")
    require(re.search(r"(?m)^  allow_implicit_invocation: false$", meta), "Explicit invocation")
    require("  products:" not in meta, "Recheck Codex interface compatibility before adding products")
    for size in ("small", "large"):
        require(f'  icon_{size}: "assets/icon.svg"' in meta, f"Icon reference: {size}")
    require('  brand_color: "#FF592E"' in meta and "$breakout" in meta, "Color and prompt")
    starter = element_text(read(ROOT / "docs" / "zh.html"), "p", "starter-text")
    require(f'  default_prompt: "{starter}"' in meta, "Codex starter")
    require(ET.parse(SKILL / "assets/icon.svg").getroot().tag.endswith("}svg"), "SVG root")
    for name in ("independent-review", "external-review"):
        require(f"(references/{name}.md)" in body, f"Missing reference: {name}")
    guides = {"en": "README.md", "zh": "README.zh-CN.md"}
    for lang, guide in guides.items():
        md = read(ROOT / guide)
        other = guides["en" if lang == "zh" else "zh"]
        require(f"]({other})" in md.partition("\n# ")[0], f"{lang}: language switch")
        check_guide_art(md, lang)
        steps = md.split('name="how-it-works"')[-1].split('name="install"')[0]
        require("**Breakout**" in steps.partition("\n1. ")[0], f"{lang}: introduce Breakout in bold")
        require("](LICENSE)" in md and "2026 GAOGAO" in md and "MIT" in md, f"{lang}: license")
        require(md.count("<details>") == md.count("</details>") >= 2, f"{lang}: disclosures")
        form = "02-report-zh.yml" if lang == "zh" else "01-report.yml"
        require(f"issues/new?template={form}" in md and (ROOT / ".github" / "ISSUE_TEMPLATE" / form).is_file(),
                f"{lang}: feedback form")
        for download in (ZIP_NAME, CHECKSUM_NAME):
            require(f"{RELEASE}{download})" in md, f"{lang}: {download}")
        blocks = re.findall(r"```text\n(.*?)\n```", md, re.S)
        require(len(blocks) == 1, f"{lang}: expected one copy block")
        install = md.split('name="install"')[-1].split('name="try"')[0]
        personal, marker, project = install.partition("<details>")
        require(marker and "</details>" in project, f"{lang}: project install disclosure")
        for user_dir, project_dir in INSTALL_PATHS:
            require(f"`{user_dir}/skills/breakout/SKILL.md`" in personal, f"{lang}: {user_dir} path")
            require(f"`{project_dir}/skills/breakout/SKILL.md`" in project.split("</details>")[0],
                    f"{lang}: {project_dir} path")
        for marker in ("@breakout", "/breakout", "$breakout", "disable-model-invocation: true"):
            require(marker in md, f"{lang}: check activation instructions: {marker}")
        require('src="assets/keys.png"' in personal, f"{lang}: missing invocation keys")
        trial = md.split('name="try"')[-1].split('name="final-release"')[0]
        require(f'src="assets/summon-{lang}.gif"' in trial, f"{lang}: missing walkthrough")
        ending = md.split('name="final-release"')[-1]
        if lang == "zh":
            require("今天，我们删去了最后一行指令。" in ending and "至此，Breakout 真正完成。" in ending
                    and "Final Release" not in md, "Chinese final letter")
        else:
            require("Today, we removed the last instruction." in ending and "Breakout is complete." in ending,
                    "English final letter")
        require(len(blocks[0].split("\n\n")) == 2, f"{lang}: two-part compact prompt")
    count = recount_replays()
    require(read(ROOT / "LICENSE").startswith("MIT License\n\nCopyright (c) 2026 GAOGAO\n"), "MIT")
    open_cases, quick = recount_open_cases()
    print(f"PASS | {len(files)} skill files | 2 guides | {check_links()} local links | MIT")
    print(f"PASS | {count} replays | {open_cases} open decisions | {quick} quick starts")
    print(f"PASS | {VERSION} ZIP | 25 handoffs and title edits | 6 published prompt trials")
    print(f"PASS | {len(motion)} README animations | {frames} frames | 4 animations and 3 stills by default")
    print("PASS | 4 chapters | 2 localized pages | 2 share cards | copy text and install paths")
    print("PASS | 45-second film | landscape and portrait | 2 caption tracks | 6 scene links")
    print("Checks saved results only. No new model runs or independent semantic grading.")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ET.ParseError, ValueError, KeyError, TypeError, IndexError, struct.error) as exc:
        print("FAIL |", exc, file=sys.stderr)
        sys.exit(1)
