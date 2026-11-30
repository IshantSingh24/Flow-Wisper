#!/usr/bin/env python3
import html
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT_DIR, "site")
OUT = os.path.join(ROOT_DIR, "build", "site")
SITE = (os.environ.get("SITE_URL") or "https://flowwisper.app/").rstrip("/") + "/"
REPO = "https://github.com/IshantSingh24/Flow-Wisper"
DOWNLOAD = REPO + "/releases/latest"
PLATFORMS = ["mac", "windows", "linux", "android"]
ASSETS = {
    "mac": {"dmg": "FlowWisper-{v}-macOS-AppleSilicon.dmg", "zip": "FlowWisper-{v}-macOS-AppleSilicon.zip",
            "intel": "FlowWisper-{v}-macOS-Intel.dmg"},
    "windows": {"x64": "FlowWisper-{v}-Windows-x64.exe", "arm64": "FlowWisper-{v}-Windows-ARM64.exe"},
    "linux": {"tar": "FlowWisper-{v}-Linux.tar.gz"},
    "android": {"apk": "FlowWisper-{v}-Android.apk"},
}
OLD_ASSETS = {("windows", "1.1.0"): {"x64": "FlowWisper-Setup.exe", "arm64": "FlowWisper-Setup-arm64.exe"}}
FIRST_INTEL = (1, 3, 0)
X = "https://x.com/flowwisper"
STATIC = ["style.css", "icon.svg", "icon.png", "og.png", "img", "audio", "share.js"]
SAMPLES = {
    "en": ("audio/meeting-en.m4a", 8.8, [(0, 0.25, 2.34), (1, 2.56, 6.97), (0, 7.17, 8.45)]),
}
SPEAK_AT = 5.5
LANGS = [("en", "")]
FONT_BASE = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900"
KINDS = [("new", "New"), ("improved", "Improved"), ("changed", "Changed"), ("fixed", "Fixed")]

e = html.escape


def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return f.read()


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def strings():
    out = {}
    for code, _ in LANGS:
        with open(os.path.join(SRC, "i18n", code + ".json"), encoding="utf-8") as f:
            out[code] = json.load(f)
    return out


def translate(text, t):
    def value(m):
        v = t.get(m.group(1))
        if not isinstance(v, str):
            sys.exit(f"site.py: no string for t.{m.group(1)}")
        return v.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
    return re.sub(r"\{\{t\.([a-z0-9_]+)\}\}", value, text)


def fill(text, values):
    for k, v in values.items():
        text = text.replace("{{" + k + "}}", v)
    if "{{" in text:
        sys.exit("site.py: unfilled placeholder near: " + text[text.index("{{"):][:40])
    return text


def en_date(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%b %-d, %Y")


def anchor(version):
    return "v" + version.replace(".", "-")


def rev():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short=12", "HEAD"], cwd=ROOT_DIR, text=True).strip()
    except Exception:
        return "dev"


def shipped_platforms(log):
    out = {}
    for r in log:
        ps = {p for i in r.get("items", []) for p in i.get("platforms", []) if p in PLATFORMS}
        out[r["version"]] = ps or {"mac"}
    return out


def downloads(released):
    shipped, out = shipped_platforms(released), {}
    for r in released:
        for p in shipped.get(r["version"], ()):
            if p not in out:
                v = r["version"]
                names = OLD_ASSETS.get((p, v), ASSETS[p])
                if p == "mac" and tuple(map(int, v.split("."))) < FIRST_INTEL:
                    names = {k: n for k, n in names.items() if k != "intel"}
                out[p] = (v, {k: f"{REPO}/releases/download/v{v}/{name.format(v=v)}" for k, name in names.items()})
    return out


PLATFORM_NAMES = {"mac": "Mac", "windows": "Windows", "linux": "Linux", "android": "Android"}


def download_cards(t, dl):
    arrow = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v12"/><path d="M6 11l6 6 6-6"/><path d="M5 20h14"/></svg>')
    cards = []
    for p in PLATFORMS:
        if p in dl:
            v, urls = dl[p]
            if p == "mac":
                acts = (f'<a class="btn btn-orange" href="{urls["dmg"]}">{arrow}{t["dlp_mac_btn"]}</a>'
                        f'<a class="alt" href="{urls["zip"]}">{t["dlp_mac_zip"]}</a>'
                        + (f'<a class="alt" href="{urls["intel"]}">{t["dlp_mac_intel"]}</a>' if "intel" in urls else ""))
            elif p == "windows":
                acts = (f'<div class="pair"><a class="btn btn-dark" href="{urls["x64"]}">x64<small>{t["dlp_win_x64"]}</small></a>'
                        f'<a class="btn btn-light" href="{urls["arm64"]}">ARM64<small>{t["dlp_win_arm"]}</small></a></div>')
            elif p == "linux":
                acts = (f'<a class="btn btn-dark" href="{urls["tar"]}">{arrow}{t["dlp_linux_btn"]}</a>'
                        f'<code class="cmd">tar xzf FlowWisper-{v}-Linux.tar.gz &amp;&amp; flowwisper-linux/install.sh</code>')
            else:
                acts = f'<a class="btn btn-dark" href="{urls["apk"]}">{arrow}{t["dlp_android_btn"]}</a>'
            ver = f'<span class="dlver">{t["version"]} {v}</span>'
        else:
            acts, ver = f'<span class="soon">{t["dlp_soon"]}</span>', ""
        cards.append(f'<section class="card dlcard" id="{p}" data-platform="{p}"><div class="dlhead"><h2>{PLATFORM_NAMES[p]}</h2>'
                     f'<span class="yours" hidden>{t["dlp_yours"]}</span></div>'
                     f'<p class="sys">{t["dlp_" + p + "_sys"]}</p>{acts}<p class="note">{t["dlp_" + p + "_note"]}</p>{ver}</section>')
    return "".join(cards)


def compare_table(t):
    head = "".join(f"<th scope=\"col\">{PLATFORM_NAMES[p]}</th>" for p in PLATFORMS)
    rows = "".join(f'<tr><th scope="row">{e(row[0])}</th>' + "".join(f"<td>{e(c)}</td>" for c in row[1:]) + "</tr>"
                   for row in t["cmp_rows"])
    return f'<table class="cmp"><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table>'


def release_html(r, latest_released):
    date = (f'<time datetime="{r["date"]}">{en_date(r["date"])}</time>' if r["date"]
            else '<span>Coming soon</span>')
    badge = '<span class="new">Latest</span>' if r["version"] == latest_released else ""
    img = ""
    if r.get("image"):
        img = f'<img src="../{e(r["image"]["src"])}" alt="{e(r["image"]["alt"])}" loading="lazy">'
    groups = []
    for kind, name in KINDS:
        items = [i for i in r["items"] if i["kind"] == kind]
        if items:
            lis = "".join(f'<li data-platforms="{" ".join(i["platforms"])}"><strong>{e(i["title"])}</strong> {e(i["text"])}</li>'
                          for i in items)
            groups.append(f'<div class="group" data-kind="{kind}"><h3><i></i>{name}</h3><ul>{lis}</ul></div>')
    a = anchor(r["version"])
    dl = (f'<a class="btn btn-dark desk" href="{REPO}/releases/tag/v{r["version"]}">Download {r["version"]}</a>'
          if r["date"] else "")
    return (f'<article class="card release rv" id="{a}">'
            f'<div class="line"><span class="ver">{r["version"]}</span>{date}{badge}'
            f'<a class="perma" href="#{a}" aria-label="Permalink for {r["version"]}">#</a></div>'
            f'<h2>{r["version"]}: {e(r["title"])}</h2><p>{e(r["summary"])}</p>{img}{"".join(groups)}'
            f'<div class="acts">{dl}<a class="btn btn-light" href="{REPO}/releases">View on GitHub</a></div></article>')


def main():
    with open(os.path.join(SRC, "changelog.json"), encoding="utf-8") as f:
        log = json.load(f)
    released = [r for r in log if r["date"]]
    if not released:
        sys.exit("site.py: changelog.json has no released version")
    latest = released[0]
    for r in log:
        for i in r["items"]:
            if not set(i.get("platforms") or ()) <= set(PLATFORMS) or not i.get("platforms"):
                sys.exit(f"site.py: changelog.json {r['version']} “{i['title']}”: platforms must be some of {PLATFORMS}")
    dl = downloads(released)
    mac_dl = dl["mac"][1]["dmg"] if "mac" in dl else DOWNLOAD
    common = {"SITE": SITE, "REPO": REPO, "DOWNLOAD": mac_dl, "VERSION": latest["version"], "REV": rev(),
              "X": X, "X_LINK": f'<a href="{X}">@flowwisper</a>'}

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for name in STATIC:
        src = os.path.join(SRC, name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(OUT, name))
        elif os.path.exists(src):
            shutil.copy2(src, OUT)
    dash = os.path.join(ROOT_DIR, "dashboard")
    if os.path.isdir(dash):
        shutil.copytree(dash, os.path.join(OUT, "judge"))
    shutil.copy2(os.path.join(ROOT_DIR, "Resources", "sample", "sample.m4a"), os.path.join(OUT, SAMPLES["en"][0]))

    tr = strings()
    urls = []

    def page(template, code, rel, extra, alternates=False, current=None, shell=False):
        t = tr[code]
        prefix = dict(LANGS)[code]
        depth = rel.count("/")
        root = "/" if shell else "../" * depth
        kind = rel[len(prefix):]
        hreflang = f'<link rel="alternate" hreflang="en" href="{SITE}{kind}">'
        primary = {"mac": "dmg", "windows": "x64", "linux": "tar", "android": "apk"}
        dl_json = {p: {"url": dl[p][1][primary[p]], "label": t["dl_" + p]} for p in PLATFORMS if p in dl}
        v = dict(common, ROOT=root, HOME=root + prefix, LANG=code,
                 DOWNLOAD_PAGE=root + prefix + "download/", DL_JSON=json.dumps(dl_json, ensure_ascii=False),
                 DOWNLOAD_CURRENT=' aria-current="page"' if current == "download" else "",
                 OG_IMAGE=SITE + "og.png",
                 CHANGELOG=root + "changelog/",
                 START_CURRENT=' aria-current="page"' if current == "start" else "",
                 CANONICAL=SITE + rel, HREFLANG=hreflang,
                 FONTS=FONT_BASE + "&amp;display=swap",
                 SCENES="".join(f"<span>{e(x)}</span>" for x in t["scenes"]),
                 SEND_JSON=json.dumps({"title": "Flow Wisper",
                                       "copied": t["send_copied"], "prompt": t["send_prompt"]}, ensure_ascii=False))
        v["HEADER"] = fill(translate(read("header.html"), t), v)
        v["FOOTER"] = fill(translate(read("footer.html"), t), v)
        if shell:
            for k in ("HEADER", "FOOTER"):
                v[k] = re.sub(r"<script>.*?</script>\n?", "", v[k], flags=re.S)
        v.update(extra)
        write(rel + "index.html", fill(translate(read(template), t), v))
        if not shell:
            urls.append(SITE + rel)

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    code, prefix = "en", ""
    t = tr[code]
    apps = "".join(f"<li>{e(a)}</li>" for a in t["apps"])
    apps += "".join(f'<li aria-hidden="true">{e(a)}</li>' for a in t["apps"])
    cards = []
    for r in log[:2]:
        when = en_date(r["date"]) if r["date"] else t["upcoming"]
        cards.append(f'<a class="card ucard rv" href="changelog/#{anchor(r["version"])}">'
                     f'<span class="when"><span class="ver">{r["version"]}</span>{when}</span>'
                     f'<strong>{e(r["title"])}</strong><span class="d">{e(r["summary"])}</span></a>')
    latest_section = ('  <section class="wrap latest" aria-labelledby="latest-t">\n'
                      f'    <div class="head rv"><h2 id="latest-t">{t["latest_h"]}</h2><a href="changelog/">{t["latest_all"]}</a></div>\n'
                      f'    <div class="rows">{"".join(cards)}</div>\n  </section>')
    app_ld = {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": "Flow Wisper", "alternateName": ["FlowWisper"], "inLanguage": t["html_lang"],
        "description": t["ld_desc"],
        "applicationCategory": "BusinessApplication",
        "operatingSystem": ["macOS 14.4", "Windows 10", "Ubuntu 22.04", "Android 10"],
        "softwareVersion": latest["version"], "url": SITE + prefix, "downloadUrl": DOWNLOAD,
        "image": SITE + "icon.png", "license": "https://www.apache.org/licenses/LICENSE-2.0",
        "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "releaseNotes": SITE + "changelog/", "codeRepository": REPO,
    }
    def road(items):
        return "".join(f"<li><b>{e(h)}</b><span>{e(p)}</span></li>" for h, p in items)
    road_next = "".join(
        f'<li><b>{e(h)}</b>' + (f'<em>{e(t["road_tag"])}</em>' if i == 1 else "") + f'<span>{e(p)}</span></li>'
        for i, (h, p) in enumerate(t["road_items"]))
    faq = "".join(
        f'<details class="card rv"{" open" if i == 0 else ""} id="faq-{"mac" if i == 0 else i + 1}">'
        f'<summary>{e(q)}<i aria-hidden="true"></i></summary><p>{e(a)}</p></details>'
        for i, (q, a) in enumerate(t["faq"]))
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["html_lang"],
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                             for q, a in t["faq"]]}
    src, length, turns = SAMPLES["en"]
    sample = {"src": src + "?v=" + common["REV"], "len": length, "turns": turns}
    page("index.html", code, prefix, {
        "SAMPLE_JSON": json.dumps(sample),
        "SPEAK_JSON": json.dumps({"src": "audio/speak-en.m4a?v=" + common["REV"], "at": SPEAK_AT}),
        "SAMPLE_LEN": f"0:{round(length):02d}",
        "APPS": apps, "LATEST_SECTION": latest_section,
        "ROAD_NEXT": road_next, "ROAD_LATER": road(t["road_later_items"]), "ROAD_NONE": road(t["road_none_items"]),
        "ROAD_NONE_HIDDEN": "" if t["road_none_items"] else " hidden",
        "REQS": "".join(f"<div><dt>{e(k)}</dt><dd>{e(val)}</dd></div>" for k, val in t["reqs"]),
        "FAQ": faq, "FAQLD": json.dumps(faq_ld, ensure_ascii=False).replace("</", "<\\/"),
        "JSONLD": json.dumps(app_ld, ensure_ascii=False).replace("</", "<\\/")})
    page("download.html", code, prefix + "download/", {
        "CARDS": download_cards(t, dl), "CMP": compare_table(t)}, current="download")
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": t["start_h1"], "inLanguage": t["html_lang"],
             "description": t["start_desc"], "totalTime": "PT5M",
             "step": [{"@type": "HowToStep", "position": i + 1, "name": t[k]} for i, k in enumerate(["s1_h", "s2_h", "s3_h"])]}
    page("start.html", code, prefix + "start/", {
        "JSONLD": json.dumps(howto, ensure_ascii=False).replace("</", "<\\/")}, current="start")
    share_text = {k[len("share_js_"):]: t[k] for k in t if k.startswith("share_js_")}
    page("share.html", code, prefix + "share/", {
        "SHARE_TEXT": json.dumps(share_text, ensure_ascii=False).replace("</", "<\\/")}, shell=True)

    counts = {k: sum(1 for r in log for i in r["items"] if i["kind"] == k) for k, _ in KINDS}
    filters = f'<button type="button" data-kind="all" aria-pressed="true">All<span>{sum(counts.values())}</span></button>'
    filters += "".join(f'<button type="button" data-kind="{k}" aria-pressed="false">{n}<span>{counts[k]}</span></button>'
                       for k, n in KINDS)
    pcounts = {p: sum(1 for r in log for i in r["items"] if p in i["platforms"]) for p in PLATFORMS}
    pfilters = '<button type="button" data-platform="all" aria-pressed="true">All platforms</button>'
    pfilters += "".join(f'<button type="button" data-platform="{p}" aria-pressed="false">{PLATFORM_NAMES[p]}<span>{pcounts[p]}</span></button>'
                        for p in PLATFORMS)
    versions = "".join(f'<a href="#{anchor(r["version"])}"><b>{r["version"]}</b>'
                       f'<span>{r["date"] or "Coming soon"}</span></a>' for r in log)
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Flow Wisper", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Changelog", "item": SITE + "changelog/"}]}
    page("changelog.html", "en", "changelog/", {
        "LATEST_VERSION": latest["version"], "LATEST_TITLE": e(latest["title"]),
        "FILTERS": filters, "PFILTERS": pfilters, "VERSIONS": versions,
        "RELEASES": "".join(release_html(r, latest["version"]) for r in log),
        "JSONLD": json.dumps(crumbs_ld, ensure_ascii=False)}, current="changelog")

    entries = []
    for r in released:
        body = "".join(f"<li><strong>{e(i['title'])}</strong> {e(i['text'])}</li>" for i in r["items"])
        entries.append(
            f"<entry><title>{r['version']}: {e(r['title'])}</title>"
            f"<id>{SITE}changelog/#{anchor(r['version'])}</id>"
            f"<link href=\"{SITE}changelog/#{anchor(r['version'])}\"/>"
            f"<updated>{r['date']}T00:00:00Z</updated>"
            f"<summary>{e(r['summary'])}</summary>"
            f"<content type=\"html\">{e('<p>' + e(r['summary']) + '</p><ul>' + body + '</ul>')}</content></entry>")
    write("feed.xml", '<?xml version="1.0" encoding="utf-8"?>\n'
          '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">'
          f'<title>Flow Wisper Changelog</title><id>{SITE}changelog/</id>'
          f'<link href="{SITE}changelog/"/><link rel="self" href="{SITE}feed.xml"/>'
          f'<updated>{latest["date"]}T00:00:00Z</updated><author><name>Flow Wisper</name><uri>{X}</uri></author>'
          + "".join(entries) + "</feed>\n")

    write("sitemap.xml", '<?xml version="1.0" encoding="utf-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    print("site.py: wrote", os.path.relpath(OUT, ROOT_DIR), "for", SITE)


if __name__ == "__main__":
    main()
