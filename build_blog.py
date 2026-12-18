#!/usr/bin/env python3
"""Static blog generator for unomarketing.net.

Reads content/posts/*.md (simple frontmatter + markdown) and writes:
  blog/index.html, blog/page/N/, blog/<slug>/index.html, blog/topic/<t>/index.html,
  blog/feed.xml, sitemap.xml, robots.txt, llms.txt

Usage:  python3 build_blog.py            (published posts only)
        python3 build_blog.py --drafts   (include drafts, marked noindex; for previews)
"""
import sys, re, json, shutil, datetime, html
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent
SITE = "https://www.unomarketing.net"
PER_PAGE = 12
TODAY = datetime.date.today()

TOPICS = {
    "paid-search": ("Paid Search", "Google Ads and Microsoft Ads: bidding, structure, query control and search trends."),
    "paid-social": ("Paid Social", "Meta, TikTok, LinkedIn, Pinterest and Reddit ads: targeting, creative and delivery."),
    "programmatic": ("Programmatic", "DSPs, CTV, display, audio and the open web: buying, supply and verification."),
    "amazon-ads": ("Amazon Ads", "Sponsored ads, DSP and retail media: structure, bidding and measurement."),
    "measurement": ("Measurement", "Attribution, incrementality, conversion tracking, privacy and the data behind decisions."),
    "creative": ("Ad Creative", "Testing, fatigue, formats and the creative that moves paid performance."),
    "company": ("Company", "How UNO Marketing works and what we believe about paid media."),
    "ai-in-ads": ("AI In Ads", "Automated bidding, AI campaign types, generative creative and what to trust."),
}
TYPES = {"brief": "Weekly Brief", "guide": "Guide", "tip": "Platform Tip", "field-notes": "Field Notes"}

BAD_DASH = re.compile("[\u2013\u2014]")


def fail(msg):
    sys.exit("BUILD ERROR: " + msg)


def parse_post(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        fail(f"{path.name}: missing frontmatter")
    meta, body = {}, m.group(2).strip()
    key = None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s", line) and key:
            meta[key].append(line.split("-", 1)[1].strip())
        else:
            k, _, v = line.partition(":")
            key, v = k.strip(), v.strip()
            meta[key] = [] if v == "" else v
    for req in ("title", "date", "topic", "type", "description", "answer"):
        if req not in meta:
            fail(f"{path.name}: missing '{req}'")
    if meta["topic"] not in TOPICS:
        fail(f"{path.name}: unknown topic {meta['topic']}")
    if meta["type"] not in TYPES:
        fail(f"{path.name}: unknown type {meta['type']}")
    for field in ("title", "description", "answer"):
        if BAD_DASH.search(meta[field]):
            fail(f"{path.name}: em/en dash in {field}")
    if BAD_DASH.search(body):
        fail(f"{path.name}: em/en dash in body (house style forbids them)")
    meta["draft"] = str(meta.get("draft", "false")).lower() == "true"
    meta["date"] = datetime.date.fromisoformat(meta["date"])
    meta["updated"] = datetime.date.fromisoformat(meta["updated"]) if meta.get("updated") else meta["date"]
    meta["slug"] = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    md = markdown.Markdown(extensions=["extra", "toc", "sane_lists"], extension_configs={"toc": {"permalink": False}})
    meta["html"] = md.convert(body)
    words = len(re.sub(r"<[^>]+>", " ", meta["html"]).split())
    meta["read"] = max(1, round(words / 220))
    meta["sources"] = [tuple(s.split("|", 1)) for s in meta.get("sources", [])]
    meta["faq"] = [tuple(s.split("|", 1)) for s in meta.get("faq", [])]
    return meta


def e(s):
    return html.escape(str(s), quote=True)


def fmt(d):
    return d.strftime("%b %-d, %Y")


def url(path):
    return SITE + path


NAV = """<header>
  <div class="wrap">
    <a href="/" class="logo"><img src="/assets/logo-header.png" alt="UNO Marketing: The Agency Brands Trust" width="152" height="52" style="height:52px; width:auto;"></a>
    <nav>
      <div class="navlinks" style="display:flex; gap:34px;">
        <a href="/#services">Services</a>
        <a href="/#industries">Industries</a>
        <a href="/#results">Case Studies</a>
        <a href="/#process">Process</a>
        <a href="/blog/" aria-current="page" style="color:var(--coral); opacity:1;">Blog</a>
        <a href="/uno-marketing-about.html">About</a>
      </div>
      <a href="/uno-marketing-book-assessment.html" class="btn btn-primary" style="margin-left:34px;">Book A Growth Assessment</a>
    </nav>
    <button class="hamburger" id="hamburgerBtn" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="mobile-menu" id="mobileMenu">
  <a href="/#services">Services</a>
  <a href="/#industries">Industries</a>
  <a href="/#results">Case Studies</a>
  <a href="/#process">Process</a>
  <a href="/blog/">Blog</a>
  <a href="/uno-marketing-about.html">About</a>
  <a href="/uno-marketing-book-assessment.html" class="btn btn-primary">Book A Growth Assessment</a>
</div>"""

FOOT = """<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a href="/"><img src="/assets/logo-footer.png" alt="UNO Marketing: The agency brands trust" width="150" height="150" loading="lazy" style="width:150px; height:auto; margin-bottom:16px;"></a>
        <p style="max-width:240px;">Performance Marketing Systems Built On Measurable Purpose.</p>
      </div>
      <div>
        <h5>Services</h5>
        <a href="/#service-paid-search">Paid Search</a><a href="/#service-paid-social">Paid Social</a><a href="/#service-programmatic">Programmatic</a><a href="/#service-ai-optimization">AI Optimization</a><a href="/#service-data-intelligence">Data Intelligence</a><a href="/#service-content-marketing">Content Marketing</a>
      </div>
      <div>
        <h5>Company</h5>
        <a href="/blog/">Blog</a><a href="/uno-marketing-about.html">About</a><a href="/#process">Process</a><a href="/uno-marketing-book-assessment.html">Contact</a>
      </div>
    </div>
    <div class="foot-bottom">
      <span>&copy; 2026 UNO Marketing. The agency brands trust.</span>
      <span>Privacy policy &middot; Terms of service</span>
    </div>
  </div>
</footer>
<script>
(function(){
  var btn=document.getElementById('hamburgerBtn'),menu=document.getElementById('mobileMenu');
  if(!btn||!menu)return;
  function set(o){menu.classList.toggle('open',o);btn.classList.toggle('active',o);btn.setAttribute('aria-expanded',o?'true':'false');document.body.classList.toggle('menu-open',o);}
  btn.addEventListener('click',function(){set(!menu.classList.contains('open'));});
  menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){set(false);});});
  window.addEventListener('resize',function(){if(window.innerWidth>900)set(false);});
})();
</script>"""

ORG = {
    "@type": "Organization", "name": "UNO Marketing", "url": SITE + "/",
    "logo": {"@type": "ImageObject", "url": SITE + "/android-chrome-512x512.png"},
}


def page(title, desc, path, body, schema=None, noindex=False, og_type="website"):
    canon = url(path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n' for s in (schema or []))
    robots = '<meta name="robots" content="noindex, nofollow">\n' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">\n'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="p:domain_verify" content="463760c11a481c3026e18e9c863aa983"/>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{e(canon)}">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="UNO Marketing Blog" href="/blog/feed.xml">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canon)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="UNO Marketing">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Caveat:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/blog.css">
{ld}</head>
<body>
{NAV}
{body}
{FOOT}
</body>
</html>
"""


def card(p, featured=False):
    cls = "post-card featured" if featured else "post-card"
    return f"""<a class="{cls}" href="/blog/{p['slug']}/">
  <span class="tag">{e(TYPES[p['type']])} &middot; {e(TOPICS[p['topic']][0])}</span>
  <h3>{e(p['title'])}</h3>
  <p>{e(p['description'])}</p>
  <div class="foot"><span>{fmt(p['date'])} &middot; {p['read']} min read</span><span class="go">Read &#8594;</span></div>
</a>"""


def chips(active=None):
    out = [f'<a class="chip{" active" if active is None else ""}" href="/blog/">All</a>']
    for k, (name, _) in TOPICS.items():
        out.append(f'<a class="chip{" active" if active == k else ""}" href="/blog/topic/{k}/">{e(name)}</a>')
    return '<div class="chips">' + "".join(out) + "</div>"


def listing(posts, title, h1, sub, path, eyebrow, active=None, pagenum=1, pages=1, noindex=False):
    if posts:
        feat = card(posts[0], True) if pagenum == 1 and active is None else ""
        rest = posts[1:] if feat else posts
        grid = f'<div class="post-grid">{feat}{"".join(card(p) for p in rest)}</div>'
    else:
        grid = '<div class="empty">New paid media posts publish every Monday, Wednesday and Friday.</div>'
    pager = ""
    if pages > 1 and active is None:
        links = []
        if pagenum > 1:
            links.append(f'<a class="btn btn-ghost-light" href="{"/blog/" if pagenum == 2 else f"/blog/page/{pagenum - 1}/"}">&#8592; Newer</a>')
        if pagenum < pages:
            links.append(f'<a class="btn btn-ghost-light" href="/blog/page/{pagenum + 1}/">Older &#8594;</a>')
        pager = '<div class="pager">' + "".join(links) + "</div>"
    body = f"""<section class="bl-hero">
  <div class="wrap bl-hero-inner">
    <div class="eyebrow">{e(eyebrow)}</div>
    <h1>{h1}</h1>
    <p class="sub">{e(sub)}</p>
  </div>
</section>
<section class="bl-main">
  <div class="wrap">
    {chips(active)}
    {grid}
    {pager}
  </div>
</section>
<section class="final-cta">
  <div class="wrap final-cta-inner">
    <h2>Your Budget Is Already Being Spent.</h2>
    <p>Let's make sure it's working. We'll audit your paid media and show you where the money is going.</p>
    <div class="ctas"><a href="/uno-marketing-book-assessment.html" class="btn btn-primary">Book A Growth Assessment &#8594;</a></div>
  </div>
</section>"""
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}]
    if active:
        crumbs.append({"@type": "ListItem", "position": 3, "name": TOPICS[active][0], "item": SITE + path})
    schema = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}]
    if active is None and pagenum == 1:
        schema.append({"@context": "https://schema.org", "@type": "Blog", "name": "UNO Marketing Blog",
                       "url": SITE + "/blog/", "publisher": ORG,
                       "description": "Paid media news, guides and platform tips from UNO Marketing."})
    return page(title, sub, path, body, schema, noindex)


def post_page(p, related):
    path = f"/blog/{p['slug']}/"
    srcs = ""
    if p["sources"]:
        items = "".join(f'<li><a href="{e(u.strip())}" rel="noopener" target="_blank">{e(n.strip())}</a></li>' for n, u in p["sources"])
        srcs = f'<div class="src-box"><h2>Sources And Further Reading</h2><ul>{items}</ul></div>'
    faq = ""
    if p["faq"]:
        items = "".join(f"<details><summary>{e(q.strip())}</summary><p>{e(a.strip())}</p></details>" for q, a in p["faq"])
        faq = f'<div class="faq-box"><h2>Frequently Asked Questions</h2>{items}</div>'
    rel = ""
    if related:
        rel = f'<section class="related"><div class="wrap"><h2>Keep Reading</h2><div class="post-grid">{"".join(card(r) for r in related)}</div></div></section>'
    upd = f" &middot; Updated {fmt(p['updated'])}" if p["updated"] != p["date"] else ""
    body = f"""<section class="bl-hero bl-hero-post">
  <div class="wrap bl-hero-inner">
    <div class="crumbs"><a href="/blog/">Blog</a> / <a href="/blog/topic/{p['topic']}/">{e(TOPICS[p['topic']][0])}</a></div>
    <div class="eyebrow">{e(TYPES[p['type']])}</div>
    <h1>{e(p['title'])}</h1>
    <div class="bl-meta"><span>Written by <b>UNO Marketing</b></span><span>{fmt(p['date'])}{upd}</span><span>{p['read']} min read</span></div>
  </div>
</section>
<article class="post-body">
  <div class="post-wrap">
    <div class="answer"><span class="lbl">The Short Answer</span><p>{e(p['answer'])}</p></div>
    <div class="prose">{p['html']}</div>
    {srcs}
    {faq}
    <p class="byline">Written by UNO Marketing. Sources are linked above. This post is our own analysis and is not a copy of any source.</p>
  </div>
</article>
{rel}
<section class="final-cta">
  <div class="wrap final-cta-inner">
    <h2>Want This Working In Your Account?</h2>
    <p>UNO Marketing manages paid search, paid social and programmatic for brands that care about return. Book a growth assessment and we'll look at your spend.</p>
    <div class="ctas"><a href="/uno-marketing-book-assessment.html" class="btn btn-primary">Book A Growth Assessment &#8594;</a><a href="/blog/" class="btn btn-ghost-dark">More Posts</a></div>
  </div>
</section>"""
    iso = lambda d: d.isoformat()
    schema = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
         "datePublished": iso(p["date"]), "dateModified": iso(p["updated"]), "mainEntityOfPage": url(path),
         "author": {"@type": "Organization", "name": "UNO Marketing", "url": SITE + "/"}, "publisher": ORG,
         "image": SITE + "/og-image.jpg", "articleSection": TOPICS[p["topic"]][0], "inLanguage": "en-US",
         "citation": [u.strip() for _, u in p["sources"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": TOPICS[p["topic"]][0], "item": SITE + f"/blog/topic/{p['topic']}/"},
            {"@type": "ListItem", "position": 4, "name": p["title"], "item": url(path)}]},
    ]
    if p["faq"]:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q.strip(), "acceptedAnswer": {"@type": "Answer", "text": a.strip()}} for q, a in p["faq"]]})
    return page(f"{p['title']} | UNO Marketing", p["description"], path, body, schema, noindex=p["draft"], og_type="article")


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def main():
    drafts = "--drafts" in sys.argv
    posts = [parse_post(f) for f in sorted((ROOT / "content/posts").glob("*.md"))]
    slugs = [p["slug"] for p in posts]
    if len(slugs) != len(set(slugs)):
        fail("duplicate slugs")
    if not drafts:
        posts = [p for p in posts if not p["draft"] and p["date"] <= TODAY]
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)

    out = ROOT / "blog"
    if out.exists():
        shutil.rmtree(out)

    pages = max(1, -(-len(posts) // PER_PAGE))
    for n in range(1, pages + 1):
        chunk = posts[(n - 1) * PER_PAGE: n * PER_PAGE]
        path = "/blog/" if n == 1 else f"/blog/page/{n}/"
        write(path.strip("/") + "/index.html", listing(
            chunk, "Paid Media Blog: News, Guides And Platform Tips | UNO Marketing",
            "Paid media, <em>explained.</em>",
            "News, guides and platform tips on paid search, paid social, programmatic and measurement, from the team that manages the budgets.",
            path, "The UNO Marketing Blog", None, n, pages))
    for k, (name, desc) in TOPICS.items():
        tp = [p for p in posts if p["topic"] == k]
        write(f"blog/topic/{k}/index.html", listing(
            tp, f"{name}: Paid Media Posts | UNO Marketing", f"{e(name)}.", desc, f"/blog/topic/{k}/", "Topic", k))
    for p in posts:
        rel = [r for r in posts if r["slug"] != p["slug"] and r["topic"] == p["topic"]][:3]
        if len(rel) < 3:
            rel += [r for r in posts if r["slug"] != p["slug"] and r not in rel][: 3 - len(rel)]
        write(f"blog/{p['slug']}/index.html", post_page(p, rel))

    live = [p for p in posts if not p["draft"]]
    # RSS
    items = "".join(
        f"<item><title>{e(p['title'])}</title><link>{url('/blog/' + p['slug'] + '/')}</link><guid>{url('/blog/' + p['slug'] + '/')}</guid>"
        f"<pubDate>{p['date'].strftime('%a, %d %b %Y 09:00:00 -0800')}</pubDate><description>{e(p['description'])}</description></item>"
        for p in live[:30])
    write("blog/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>UNO Marketing Blog</title><link>{SITE}/blog/</link>'
          f"<description>Paid media news, guides and platform tips from UNO Marketing.</description><language>en-us</language>{items}</channel></rss>\n")

    # sitemap
    static = ["/", "/uno-marketing-about.html", "/uno-marketing-book-assessment.html", "/uno-case-study-hospital-system.html",
              "/uno-case-study-ecommerce-apparel.html", "/uno-case-study-b2b-saas.html", "/blog/"]
    urls = [(u, None) for u in static]
    urls += [(f"/blog/topic/{k}/", None) for k in TOPICS if any(p["topic"] == k for p in live)]
    urls += [(f"/blog/page/{n}/", None) for n in range(2, pages + 1)]
    urls += [(f"/blog/{p['slug']}/", p["updated"].isoformat()) for p in live]
    sm = "".join(f"<url><loc>{SITE}{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>" for u, d in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')

    write("robots.txt", "User-agent: *\nAllow: /\n\n"
          "User-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: ChatGPT-User\nAllow: /\n\n"
          "User-agent: PerplexityBot\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nUser-agent: Claude-SearchBot\nAllow: /\n\n"
          "User-agent: Google-Extended\nAllow: /\n\n" f"Sitemap: {SITE}/sitemap.xml\n")

    lines = ["# UNO Marketing", "",
             "> UNO Marketing is an AI-driven performance marketing agency. Paid search, paid social, programmatic and data intelligence engineered for profitable growth.", "",
             "## Main pages", f"- [Home]({SITE}/)", f"- [About]({SITE}/uno-marketing-about.html)",
             f"- [Book a growth assessment]({SITE}/uno-marketing-book-assessment.html)", "",
             "## Blog (paid media news, guides and platform tips, published Monday, Wednesday and Friday)", f"- [All posts]({SITE}/blog/)"]
    lines += [f"- [{p['title']}]({SITE}/blog/{p['slug']}/): {p['description']}" for p in live]
    write("llms.txt", "\n".join(lines) + "\n")
    print(f"built {len(posts)} posts ({len(live)} live, {len(posts) - len(live)} draft), {pages} index page(s)")


if __name__ == "__main__":
    main()
