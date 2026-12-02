#!/usr/bin/env python3
"""Build the jakeuj.com portal (index.html) into a built Pages site directory.

Reads portal/sites.json and the publication data used for the RSS feed, then:
  * writes <site>/index.html (replaces Writerside's redirect stub),
  * adds the root URL to <site>/sitemap.xml,
  * adds Sitemap lines for project sites already served from jakeuj.com to <site>/robots.txt.

Running it again on the same site directory gives the same result.
Python standard library only.
"""

import argparse
from datetime import datetime, timedelta, timezone
import html
import json
from pathlib import Path
import shutil
from string import Template
import sys
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PORTAL = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))

import publication  # noqa: E402  (shared loader for data/posts.json)

SITE_URL = "https://jakeuj.com/"
NOTES_URL = "https://jakeuj.com/default.html"
OG_IMAGE = "https://jakeuj.com/portal/portal-og.png"
TITLE = "Jakeuj｜技術筆記與作品"
DESCRIPTION = (
    "Jakeuj 的個人網站入口：.NET、ABP、Azure、Docker、AI 工具與 macOS 的技術筆記，"
    "以及 Guild Wars 2、Path of Exile 中文化與各種瀏覽器小工具。"
)
GITHUB = "https://github.com/jakeuj"
LATEST_COUNT = 5
TOPICS = [
    (".NET／C#", "c-sharp.html"),
    ("ABP", "abp.html"),
    ("Azure", "azure.html"),
    ("Docker", "docker.html"),
    ("AI／LLM", "llm.html"),
    ("macOS 開發環境", "macos-dotfiles-guide.html"),
]
REQUIRED = ("slug", "name", "description", "category", "url", "repo")

THEME_SCRIPT = """(function () {
  try {
    var t = localStorage.getItem("jakeuj-portal:theme");
    if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
  } catch (e) {}
})();"""

TOGGLE_SCRIPT = """(function () {
  var root = document.documentElement;
  var btn = document.getElementById("theme-toggle");
  if (!btn) return;
  var systemTheme = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function current() {
    var t = root.getAttribute("data-theme");
    if (t) return t;
    return systemTheme && systemTheme.matches ? "dark" : "light";
  }
  function label() {
    btn.setAttribute("aria-label", current() === "dark" ? "切換為淺色模式" : "切換為深色模式");
  }
  btn.addEventListener("click", function () {
    var next = current() === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("jakeuj-portal:theme", next); } catch (e) {}
    label();
  });
  if (systemTheme) {
    if (systemTheme.addEventListener) systemTheme.addEventListener("change", label);
    else if (systemTheme.addListener) systemTheme.addListener(label);
  }
  label();
  btn.disabled = false;
})();"""

PAGE = Template("""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<meta name="description" content="$description">
<link rel="canonical" href="$site_url">
<link rel="icon" type="image/png" sizes="16x16" href="portal/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="portal/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="portal/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="portal/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Jakeuj 筆記本 RSS" href="https://jakeuj.com/feed.xml">
<meta name="theme-color" content="#fff8f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1a1316" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jakeuj">
<meta property="og:locale" content="zh_TW">
<meta property="og:title" content="$title">
<meta property="og:description" content="$description">
<meta property="og:url" content="$site_url">
<meta property="og:image" content="$og_image">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Jakeuj 筆記本">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@jakeuj">
<meta name="twitter:creator" content="@jakeuj">
<meta name="twitter:title" content="$title">
<meta name="twitter:description" content="$description">
<meta name="twitter:image" content="$og_image">
<meta name="twitter:image:alt" content="Jakeuj 筆記本">
<script type="application/ld+json">$jsonld</script>
<script>$theme_script</script>
<style>
$css</style>
</head>
<body>
<a class="skip-link" href="#main">跳到主要內容</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="./" aria-label="Jakeuj 首頁">
      <picture>
        <source type="image/webp" media="(max-resolution: 3dppx)" srcset="portal/brand-70.webp 1x, portal/brand-140.webp 2x, portal/brand-210.webp 3x">
        <img src="images/hatsune-miku-seeklogo.svg" alt="" width="70" height="30">
      </picture>
      <span>Jakeuj</span>
    </a>
    <nav class="site-nav" aria-label="主要導覽">
      <a href="#notes">筆記</a>
      <a href="#projects">作品</a>
      <a href="$github">GitHub</a>
    </nav>
    <button class="theme-toggle" id="theme-toggle" type="button" aria-label="切換深淺色模式" disabled>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg>
    </button>
  </div>
</header>
<main id="main" tabindex="-1">
  <div class="hero">
    <div class="wrap hero-grid">
      <h1><span class="hero-name">Jakeuj 的</span><span class="accent">筆記</span>與<span class="accent">作品</span></h1>
      <div class="avatar">
        <picture>
          <source type="image/webp" srcset="portal/avatar-96.webp 96w, portal/avatar-128.webp 128w, portal/avatar-192.webp 192w, portal/avatar-256.webp 256w" sizes="(min-width: 768px) 174px, 62px">
          <img src="portal/avatar-192.png" alt="Jakeuj 的初音頭像" width="192" height="192">
        </picture>
      </div>
      <p class="lead">.NET、ABP、Azure、Docker、AI 與 macOS 筆記。也分享遊戲中文化、插件和瀏覽器工具。</p>
      <div class="actions">
        <a class="btn btn-primary" href="default.html">閱讀技術筆記</a>
        <a class="btn btn-ghost" href="#projects">看看作品</a>
      </div>
    </div>
  </div>

  <section id="notes" aria-labelledby="notes-title" tabindex="-1">
    <div class="wrap">
      <div class="section-head">
        <h2 id="notes-title">技術筆記</h2>
      </div>
      <div class="notes-grid">
        <div class="panel latest">
          <h3>最新文章</h3>
          <ol class="posts" role="list">
$latest
          </ol>
          <ul class="post-links" role="list">
            <li><a href="recent-posts.html">依日期瀏覽所有文章</a></li>
            <li><a href="feed.xml">RSS 訂閱</a></li>
          </ul>
        </div>
        <div class="panel notes-topics">
          <h3 id="topics-title">筆記主題</h3>
          <ul class="chips" aria-labelledby="topics-title" role="list">
$topics
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section id="projects" aria-labelledby="projects-title" tabindex="-1">
    <div class="wrap">
      <div class="section-head">
        <h2 id="projects-title">作品與工具</h2>
        <p>都是開源專案，原始碼在 GitHub。</p>
      </div>
$categories
    </div>
  </section>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>© $year <a rel="author" href="default.html#about-jakeuj">Jakeuj</a></p>
    <ul>
      <li><a href="default.html">技術筆記</a></li>
      <li><a href="feed.xml">RSS</a></li>
      <li><a href="$github">GitHub</a></li>
      <li><a href="https://www.linkedin.com/in/jakeuj/">LinkedIn</a></li>
      <li><a href="https://www.youtube.com/@Jakeuj">YouTube</a></li>
    </ul>
  </div>
</footer>
<script>$toggle_script</script>
</body>
</html>
""")


def esc(value):
    return html.escape(value, quote=True)


def load_sites(path=PORTAL / "sites.json"):
    data = json.loads(path.read_text(encoding="utf-8"))
    person = data.setdefault("person", {
        "name": "Jakeuj",
        "url": SITE_URL,
        "sameAs": [GITHUB, "https://www.linkedin.com/in/jakeuj/", "https://www.youtube.com/@Jakeuj"],
    })
    if not isinstance(person, dict):
        raise ValueError("person must be an object")
    if not isinstance(person.get("name"), str) or not person["name"].strip():
        raise ValueError("person.name must be a non-empty string")
    validate_profile_url(person.get("url"), "person.url")
    if not isinstance(person.get("sameAs", []), list):
        raise ValueError("person.sameAs must be an array of https URLs")
    for url in person.get("sameAs", []):
        validate_profile_url(url, "person.sameAs")
    categories = data["categories"]
    category_ids = [c["id"] for c in categories]
    if len(set(category_ids)) != len(category_ids):
        raise ValueError("Duplicate category id")
    slugs, aliases = set(), set()
    for site in data["sites"]:
        missing = [k for k in REQUIRED if not str(site.get(k, "")).strip()]
        if missing:
            raise ValueError(f"Site {site.get('slug', '?')} missing {', '.join(missing)}")
        slug = site["slug"]
        if slug in slugs:
            raise ValueError(f"Duplicate slug: {slug}")
        slugs.add(slug)
        if slug != slug.lower() or "/" in slug:
            raise ValueError(f"Slug must be lowercase without slashes: {slug}")
        if site["category"] not in category_ids:
            raise ValueError(f"Unknown category for {slug}: {site['category']}")
        url = urlsplit(site["url"])
        if url.scheme != "https" or not url.netloc or not url.path.endswith("/"):
            raise ValueError(f"Site URL must be https and end with '/': {site['url']}")
        if url.netloc == "jakeuj.com" and url.path != f"/{slug}/":
            raise ValueError(f"jakeuj.com URL must be /{slug}/: {site['url']}")
        if "sitemap" in site and not isinstance(site["sitemap"], bool):
            raise ValueError(f"sitemap must be true/false: {slug}")
        for alias in site.get("aliases", []):
            if not alias or "/" in alias or alias.startswith(".") or alias in aliases:
                raise ValueError(f"Bad or duplicate alias for {slug}: {alias!r}")
            aliases.add(alias)
        for path in site.get("disallow", []):
            if not path or path.startswith("/") or not path.endswith("/"):
                raise ValueError(f"disallow entries are relative directories ending in '/': {slug}: {path!r}")
    if aliases & slugs:
        raise ValueError(f"Alias collides with a slug: {sorted(aliases & slugs)}")
    return data


def validate_profile_url(value, field):
    if not isinstance(value, str) or any(c.isspace() for c in value):
        raise ValueError(f"{field} must be an https URL")
    url = urlsplit(value)
    if url.scheme != "https" or not url.hostname or url.username is not None or url.password is not None:
        raise ValueError(f"{field} must be an https URL without credentials")
    # Accessing port also rejects malformed authority/port values.
    _ = url.port


def on_main_host(site):
    return urlsplit(site["url"]).netloc == "jakeuj.com"


ALIAS_PAGE = Template("""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex">
<title>已搬到新網址</title>
<link rel="canonical" href="$target">
<script>location.replace("$path" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url=$path">
</head>
<body>
<p>這個頁面已搬到 <a href="$path">$target</a>。</p>
</body>
</html>
""")


def write_aliases(site_dir, sites):
    """Old repo names become /<alias>/index.html redirect stubs (jakeuj.github.io/<OldRepo>/ links)."""
    written = []
    for s in sites:
        if not on_main_host(s):
            continue
        for alias in s.get("aliases", []):
            folder = Path(site_dir) / alias
            page = folder / "index.html"
            if folder.exists() and not page.exists():
                raise ValueError(f"Alias path already used by the site: /{alias}/")
            if page.exists() and "已搬到新網址" not in page.read_text(encoding="utf-8"):
                raise ValueError(f"Alias would overwrite a real page: /{alias}/")
            folder.mkdir(exist_ok=True)
            page.write_text(ALIAS_PAGE.substitute(path=f"/{s['slug']}/", target=s["url"]), encoding="utf-8")
            written.append(alias)
    return written


def robots_disallows(sites):
    return [f"Disallow: /{s['slug']}/{d}" for s in sites if on_main_host(s) for d in s.get("disallow", [])]


def project_sitemaps(sites):
    return [s["url"] + "sitemap.xml" for s in sites if s.get("sitemap") and on_main_host(s)]


def render_topics():
    return "\n".join(
        f'            <li><a href="{esc(href)}">{esc(name)}</a></li>' for name, href in TOPICS
    )


def render_latest(posts):
    items = []
    for p in posts[:LATEST_COUNT]:
        path = urlsplit(p["url"]).path.lstrip("/")
        items.append(
            "            <li>"
            f'<a href="{esc(path)}">{esc(p["title"])}</a>'
            f'<time datetime="{esc(p["published"])}">{esc(p["published"])}</time>'
            f'<p>{esc(p["summary"])}</p>'
            "</li>"
        )
    return "\n".join(items)


def render_categories(data):
    links = []
    blocks = []
    for cat in data["categories"]:
        sites = [s for s in data["sites"] if s["category"] == cat["id"]]
        if not sites:
            continue
        target = f'cat-{cat["id"]}'
        name = esc(cat["name"])
        links.append(f'        <li><a href="#{quote(target, safe="")}">{name}</a></li>')
        cards = []
        for s in sites:
            href = urlsplit(s["url"]).path if on_main_host(s) else s["url"]
            shown = "jakeuj.com" + href if on_main_host(s) else urlsplit(s["url"]).netloc
            cards.append(
                '          <article class="card">\n'
                f'            <h4><a href="{esc(href)}">{esc(s["name"])}</a></h4>\n'
                f'            <p>{esc(s["description"])}</p>\n'
                '            <p class="meta">'
                f'<span class="path">{esc(shown)}</span>'
                f'<a href="{esc(GITHUB + "/" + s["repo"])}" aria-label="{esc(s["name"] + " 的 GitHub 原始碼")}">GitHub</a></p>\n'
                "          </article>"
            )
        blocks.append(
            '      <div class="category">\n'
            f'        <h3 id="{esc(target)}" tabindex="-1">{name}</h3>\n'
            f'        <p>{esc(cat["description"])}</p>\n'
            '        <div class="cards">\n' + "\n".join(cards) + "\n        </div>\n"
            "      </div>"
        )
    if not links:
        return ""
    return "\n".join([
        '      <nav class="category-nav" aria-label="作品分類">',
        '        <ul class="chips">',
        *links,
        "        </ul>",
        "      </nav>",
        *blocks,
    ])


def render_jsonld(data):
    website = {
        "@type": "WebSite",
        "@id": f"{SITE_URL}#website",
        "url": SITE_URL,
        "name": "Jakeuj",
        "alternateName": ["Jakeuj 筆記本", "jakeuj.com"],
        "description": DESCRIPTION,
        "inLanguage": "zh-TW",
        "publisher": {"@id": f"{SITE_URL}#person"},
        "mainEntity": {"@id": f"{SITE_URL}#projects"},
    }
    person = {
        "@type": "Person",
        "@id": f"{SITE_URL}#person",
        "name": data["person"]["name"],
        "url": data["person"]["url"],
    }
    if data["person"].get("sameAs"):
        person["sameAs"] = data["person"]["sameAs"]
    sites = [s for cat in data["categories"] for s in data["sites"]
             if s["category"] == cat["id"] and on_main_host(s)]
    projects = {
        "@type": "ItemList",
        "@id": f"{SITE_URL}#projects",
        "name": "作品與工具",
        "numberOfItems": len(sites),
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": s["name"],
             "description": s["description"], "url": s["url"]}
            for i, s in enumerate(sites, 1)
        ],
    }
    graph = {"@context": "https://schema.org", "@graph": [website, person, projects]}
    # Escape '<' so user-provided text cannot terminate the HTML script element.
    return json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def render_page(data, posts, year):
    return PAGE.substitute(
        title=esc(TITLE),
        description=esc(DESCRIPTION),
        site_url=SITE_URL,
        og_image=OG_IMAGE,
        github=GITHUB,
        jsonld=render_jsonld(data),
        theme_script=THEME_SCRIPT,
        toggle_script=TOGGLE_SCRIPT,
        css=(PORTAL / "portal.css").read_text(encoding="utf-8"),
        topics=render_topics(),
        latest=render_latest(posts),
        categories=render_categories(data),
        year=year,
    )


def update_sitemap(path):
    text = path.read_text(encoding="utf-8")
    entry = f"<url><loc>{SITE_URL}</loc><changefreq>weekly</changefreq><priority>1</priority></url>"
    if f"<loc>{SITE_URL}</loc>" in text:
        return False
    marker = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    if marker not in text:
        raise ValueError("sitemap.xml has no <urlset> opening tag")
    path.write_text(text.replace(marker, marker + entry, 1), encoding="utf-8")
    return True


def update_robots(path, sitemaps, disallows=()):
    lines = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    present = {line.strip() for line in lines}
    new_rules = [rule for rule in disallows if rule not in present]
    if new_rules:
        start = next(i for i, line in enumerate(lines) if line.strip().lower() == "user-agent: *")
        end = start + 1
        while end < len(lines) and lines[end].strip() and not lines[end].lower().startswith("sitemap:"):
            end += 1
        lines[end:end] = new_rules
    added = [f"Sitemap: {url}" for url in sitemaps if f"Sitemap: {url}" not in present]
    if added or new_rules:
        path.write_text("\n".join(lines + added) + "\n", encoding="utf-8")
    return added + new_rules


def build(site, root=ROOT, sites_path=PORTAL / "sites.json", now=None):
    site = Path(site)
    data = load_sites(sites_path)
    posts = publication.load(root)["posts"]
    if len(posts) < LATEST_COUNT:
        raise ValueError("Not enough published posts for the latest list")
    now = now or datetime.now(timezone(timedelta(hours=8)))
    shutil.copytree(PORTAL / "assets", site / "portal", dirs_exist_ok=True)
    (site / "index.html").write_text(render_page(data, posts, now.year), encoding="utf-8")
    update_sitemap(site / "sitemap.xml")
    added = update_robots(site / "robots.txt", project_sitemaps(data["sites"]), robots_disallows(data["sites"]))
    aliases = write_aliases(site, data["sites"])
    return {"sites": len(data["sites"]), "robots_added": added, "aliases": aliases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, help="built Pages directory (e.g. dir)")
    parser.add_argument("--check", action="store_true", help="validate sites.json only")
    args = parser.parse_args()
    try:
        if args.check:
            data = load_sites()
            print(f"Portal check: OK ({len(data['sites'])} sites)")
            return 0
        if not args.site:
            parser.error("--site is required unless --check is given")
        result = build(args.site)
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as e:
        print(f"Portal build failed: {e}", file=sys.stderr)
        return 1
    print(f"Portal build: OK ({result['sites']} sites, robots +{len(result['robots_added'])}, aliases {len(result['aliases'])})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
