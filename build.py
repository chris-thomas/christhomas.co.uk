from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
import math
import re
import shutil

import frontmatter as fm
import markdown
from fasthtml.common import *
from monsterui.all import *

DIST = Path("dist")
POSTS_DIR = Path("content/posts")
STATIC_DIR = Path("static")
SITE_URL = "https://christhomas.co.uk"
SITE_AUTHOR = "Chris Thomas"
CONTACT_EMAIL = "chris@thoughtvector.net"
GITHUB_URL = "https://github.com/chris-thomas"
MICROBLOG_URL = "https://microblog.christhomas.co.uk/"
LINKEDIN_URL = "https://www.linkedin.com/in/christhomasuk/"
X_URL = "https://x.com/chris_thomas_uk"

# MonsterUI Stone theme with syntax highlighting (Highlight.js) and LaTeX math (KaTeX)
HDRS = Theme.stone.headers(highlightjs=True, katex=True)


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_-]+", "-", s).strip("-")


def post_url_path(date_str: str, slug: str) -> str:
    parts = date_str.split("-")
    if len(parts) == 3:
        y, m, d = parts
        return f"/blog/{y}/{m}/{d}/{slug}/"
    return f"/articles/{slug}/"


def estimate_read_minutes(text: str) -> int:
    words = len(re.findall(r"\b\w+\b", text))
    return max(1, math.ceil(words / 220))


def wrap_tables(html: str) -> str:
    return re.sub(
        r"(<table\b[^>]*>.*?</table>)",
        r'<div class="table-scroll">\1</div>',
        html,
        flags=re.DOTALL,
    )


def layout(
    title: str,
    *content,
    description: str = "Personal technical monograph, AI engineering, independent research, and writing by Chris Thomas in Birmingham, UK.",
    canonical_path: str = "/",
    canonical_url: str | None = None,
    page_title_full: str | None = None,
):
    full_title = page_title_full or f"{title} - {SITE_AUTHOR}"
    resolved_canonical = canonical_url.strip() if canonical_url else f"{SITE_URL}{canonical_path}"
    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title(full_title),
            Meta(name="description", content=description),
            Meta(name="author", content=SITE_AUTHOR),
            Link(rel="canonical", href=resolved_canonical),
            Meta(property="og:title", content=full_title),
            Meta(property="og:description", content=description),
            Meta(property="og:url", content=resolved_canonical),
            Meta(property="og:type", content="website"),
            *HDRS,
            Link(rel="preconnect", href="https://fonts.googleapis.com"),
            Link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
            Link(
                rel="stylesheet",
                href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap",
            ),
            Link(rel="stylesheet", href="/style.css"),
            Link(rel="alternate", type="application/rss+xml", title="Chris Thomas - Articles", href="/rss.xml"),
        ),
        Body(
            Container(
                Header(
                    Div(
                        A("Chris Thomas", href="/", cls="site-brand"),
                        Nav(
                            A("Home", href="/", cls="nav-link"),
                            A("Articles", href="/articles/", cls="nav-link"),
                            A(
                                "Lab Notes ↗",
                                href=MICROBLOG_URL,
                                target="_blank",
                                rel="noopener",
                                cls="nav-link",
                            ),
                            A(
                                "GitHub",
                                href=GITHUB_URL,
                                target="_blank",
                                rel="noopener",
                                cls="nav-link",
                            ),
                            A("Contact", href=f"mailto:{CONTACT_EMAIL}", cls="nav-link"),
                            cls="site-nav",
                            aria_label="Primary navigation",
                        ),
                        cls="header-inner",
                    ),
                    cls="site-header",
                ),
                Main(*content),
                Footer(
                    Div(
                        P(
                            "© Chris Thomas · Birmingham, UK",
                            cls="footer-copy",
                        ),
                        Div(
                            A("Email", href=f"mailto:{CONTACT_EMAIL}", cls="footer-link"),
                            A(
                                "Lab Notes",
                                href=MICROBLOG_URL,
                                target="_blank",
                                rel="noopener",
                                cls="footer-link",
                            ),
                            A(
                                "GitHub",
                                href=GITHUB_URL,
                                target="_blank",
                                rel="noopener",
                                cls="footer-link",
                            ),
                            A("LinkedIn", href=LINKEDIN_URL, target="_blank", rel="noopener", cls="footer-link"),
                            A("X", href=X_URL, target="_blank", rel="noopener", cls="footer-link"),
                            A("RSS", href="/rss.xml", cls="footer-link"),
                            cls="footer-links",
                        ),
                        cls="footer-inner",
                    ),
                    cls="site-footer",
                ),
                cls=("site-container", ContainerT.lg),
            )
        ),
        lang="en",
    )


def write_html(path: Path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("<!DOCTYPE html>\n" + to_xml(doc), encoding="utf-8")


def load_posts():
    md = markdown.Markdown(
        extensions=["fenced_code", "tables", "toc", "attr_list", "sane_lists"]
    )
    posts = []
    if not POSTS_DIR.exists():
        return posts
    for f in sorted(POSTS_DIR.glob("*.md"), reverse=True):
        post = fm.load(f)
        md.reset()
        title = str(post.get("title", f.stem))
        date_str = str(post.get("date", ""))
        slug = str(post.get("slug", "")).strip() or slugify(title)
        url_path = post_url_path(date_str, slug)
        canonical_url = str(post.get("canonical_url", "")).strip() or None
        raw_html = md.convert(post.content)
        html_content = wrap_tables(raw_html)
        posts.append(
            {
                "filename": f.name,
                "slug": slug,
                "url": url_path,
                "canonical_url": canonical_url,
                "title": title,
                "date": date_str,
                "year": date_str[:4] if len(date_str) >= 4 else "",
                "category": str(post.get("category", "Notes")),
                "featured": bool(post.get("featured", False)),
                "summary": str(post.get("summary", "")),
                "read_minutes": estimate_read_minutes(post.content),
                "html": html_content,
            }
        )
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)


def rfc822_date(date_str: str) -> str:
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        return format_datetime(dt)
    except ValueError:
        return date_str


def build_rss(posts):
    items = []
    for p in posts[:25]:
        link = f"{SITE_URL}{p['url']}"
        items.append(
            f"""  <item>
    <title>{xml_escape(p['title'])}</title>
    <link>{xml_escape(link)}</link>
    <guid isPermaLink="true">{xml_escape(link)}</guid>
    <category>{xml_escape(p['category'])}</category>
    <description>{xml_escape(p['summary'])}</description>
    <pubDate>{xml_escape(rfc822_date(p['date']))}</pubDate>
  </item>"""
        )
    items_xml = "\n".join(items)
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Chris Thomas - Technical Articles</title>
  <link>{SITE_URL}/articles/</link>
  <atom:link href="{SITE_URL}/rss.xml" rel="self" type="application/rss+xml" />
  <description>Curated technical articles on AI architecture, embeddings, RAG, evaluation, and computer vision.</description>
  <language>en-gb</language>
{items_xml}
</channel>
</rss>
"""
    (DIST / "rss.xml").write_text(rss, encoding="utf-8")


def build_sitemap(posts):
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    entries = [
        f"""  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>{today}</lastmod>
  </url>""",
        f"""  <url>
    <loc>{SITE_URL}/articles/</loc>
    <lastmod>{today}</lastmod>
  </url>""",
    ]
    for p in posts:
        entries.append(
            f"""  <url>
    <loc>{xml_escape(SITE_URL + p['url'])}</loc>
    <lastmod>{xml_escape(p['date'] or today)}</lastmod>
  </url>"""
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")


def research_entry(label: str, title: str, body_parts: list, links: list | None = None):
    link_nodes = []
    if links:
        for idx, (text, href, external) in enumerate(links):
            if idx > 0:
                link_nodes.append(Span(" · ", cls="meta-mono"))
            kwargs = {"target": "_blank", "rel": "noopener"} if external else {}
            link_nodes.append(A(text, href=href, cls="inline-link entry-link", **kwargs))
    return Li(
        Span(label, cls="entry-label meta-mono"),
        Div(
            H3(title, cls="entry-title"),
            P(*body_parts, cls="entry-body"),
            P(*link_nodes, cls="entry-links") if link_nodes else "",
            cls="entry-content",
        ),
        cls="monograph-row",
    )


def background_row(label: str, *body):
    return Li(
        Span(label, cls="highlight-label meta-mono"),
        Div(*body, cls="highlight-body"),
        cls="highlight-row",
    )


def build_homepage(posts):
    featured = [p for p in posts if p["featured"]][:5] or posts[:5]

    return layout(
        "AI Engineer, Researcher & Technical Writer",
        # Hero
        Section(
            P("AI ENGINEER · RESEARCHER · TECHNICAL WRITER", cls="meta-mono mb-3"),
            H1(
                "Understanding and building AI systems from first principles.",
                cls="hero-title prose-width",
            ),
            P(
                "I'm a UK-based AI and software engineer interested in how modern models actually work under the hood, from diffusion loss functions and model architectures to edge computer vision, neuro-symbolic reasoning, and assistive robotics. I write regularly about my experiments, read papers closely, and build practical systems.",
                cls="hero-lead hero-lead-tight prose-width",
            ),
            P(
                "My article on ",
                A(
                    "Convolutional Neural Networks",
                    href="/blog/2019/05/27/an-introduction-to-convolutional-neural-networks/",
                    cls="inline-link",
                ),
                " has been used as required reading in a course at UNSW Sydney and cited in a lecture at CNRS (France's national public research organisation), a 2023 NIE Singapore paper and a Louisiana State University master's thesis.",
                cls="hero-lead prose-width",
            ),
            Div(
                A(
                    "Read my Lab Notes ↗",
                    href=MICROBLOG_URL,
                    target="_blank",
                    rel="noopener",
                    cls="hero-link",
                ),
                Span("·", cls="meta-mono"),
                A("Selected Articles", href="/articles/", cls="hero-link"),
                cls="hero-links",
            ),
            cls="section-hero",
        ),
        # 1. Selected Research & Experiments
        Section(
            Div(
                P("01 / RESEARCH & EXPERIMENTS", cls="meta-mono section-kicker"),
                H2("Selected Research & Experiments", cls="section-heading"),
            ),
            Ul(
                research_entry(
                    "2025 · IWDC",
                    "Assistive AI & Quadruped Robotics for Working Dogs",
                    [
                        "Collaborating with the former Head of Breeding at Guide Dogs UK on AI-powered dog behaviour assessment and robotic quadrupeds as assistive technology. Presented at the International Working Dog Conference (IWDC) 2025.",
                    ],
                ),
                research_entry(
                    "JUNE 2023 · DIFFUSION",
                    "Perceptual Latent Loss for Diffusion",
                    [
                        "Encoded ImageNet (14M images) into ",
                        Code("sd-vae-ft-ema", cls="inline-code"),
                        " latents, trained a ResBlock latent classifier (65.7% accuracy), and used its intermediate activations alongside MSE to train a latent diffusion U-Net from scratch on a single 10GB RTX 3080, producing visibly sharper CelebA-HQ and LSUN generations than MSE alone in under 12 hours, 17 months before Meta's ICLR 2025 paper ",
                        Em("Boosting Latent Diffusion with Perceptual Objectives"),
                        " (arXiv:2411.04873).",
                    ],
                    links=[
                        (
                            "GitHub Notebook ↗",
                            "https://github.com/chris-thomas/fastai2022/blob/main/30_celeb_diffusion-latents-mse-with-latent-perceptual-loss.ipynb",
                            True,
                        ),
                        (
                            "Write-up",
                            "/blog/2023/11/26/save-time-resources-and-money-with-latent-diffusion-based-image-generation/",
                            False,
                        ),
                    ],
                ),
                research_entry(
                    "FEB 2019 · VISION",
                    "Unified Non-GAN Super-Resolution & Restoration",
                    [
                        "Explored training a single non-GAN U-Net with perceptual feature loss to invert multiple simultaneous degradations (downscaling, variable compression, noise, overlaid text, and hole-punching/inpainting).",
                    ],
                    links=[
                        (
                            "Article",
                            "/blog/2019/02/24/deep-learning-based-super-resolution-without-using-a-gan/",
                            False,
                        ),
                    ],
                ),
                research_entry(
                    "PROTOTYPES",
                    "Recent Technical Prototypes",
                    [
                        "Semantic Similarity Rating (SSR) with synthetic personas for asset prediction; AI workflows with STL/3D meshes; product-consistent diffusion LoRAs.",
                    ],
                ),
                research_entry(
                    "BENCHMARK",
                    "Fashion-MNIST Leaderboard",
                    [
                        "#1 across 5, 20, and 50 epochs on Jeremy Howard's non-pretrained fast.ai benchmark (94.9% at 5 epochs, 95.8% at 50 epochs).",
                    ],
                ),
                cls="monograph-list",
            ),
            id="research",
            cls="editorial-section",
        ),
        # 2. Writing & Lab Notes
        Section(
            Div(
                P("02 / WRITING & LAB NOTES", cls="meta-mono section-kicker"),
                H2("Writing & Lab Notes", cls="section-heading"),
            ),
            Div(
                P(
                    Strong("Lab Notes"),
                    " at ",
                    A(
                        "microblog.christhomas.co.uk ↗",
                        href=MICROBLOG_URL,
                        target="_blank",
                        rel="noopener",
                        cls="inline-link",
                    ),
                    " is my active learning-in-public notebook: model architecture dives, API observations, Arena.ai experiments, and close reading notes published straight from working notebooks.",
                    cls="lab-notes-text prose-width",
                ),
                cls="lab-notes-callout mb-8",
            ),
            P("SELECTED CURATED ESSAYS", cls="meta-mono mb-3"),
            Ul(
                *[
                    Li(
                        Div(
                            Div(
                                A(p["title"], href=p["url"], cls="post-list-title"),
                                P(p["summary"], cls="post-list-summary") if p["summary"] else "",
                                cls="post-list-main",
                            ),
                            Div(
                                Span(p["category"], cls="meta-mono post-cat"),
                                Span(p["date"], cls="meta-mono post-date"),
                                cls="post-list-meta",
                            ),
                            cls="post-list-row",
                        ),
                        cls="post-list-item",
                    )
                    for p in featured
                ],
                cls="post-list mb-6",
            ),
            Div(
                A(f"Browse all {len(posts)} articles", href="/articles/", cls="hero-link"),
                Span("·", cls="meta-mono"),
                A(
                    "Visit Lab Notes ↗",
                    href=MICROBLOG_URL,
                    target="_blank",
                    rel="noopener",
                    cls="hero-link",
                ),
                cls="hero-links",
            ),
            id="writing",
            cls="editorial-section",
        ),
        # 3. Selected Production Work & Background
        Section(
            Div(
                P("03 / BACKGROUND", cls="meta-mono section-kicker"),
                H2("Selected Production Work & Background", cls="section-heading"),
            ),
            Ul(
                background_row(
                    "REVIEW & EDUCATION",
                    P(
                        "Technical reviewer for Springer/Apress (",
                        Em("PyTorch Recipes"),
                        ", 2nd ed.) and Imagination Technologies' Global Edge AI university curriculum (with Madrid and Peking Universities); local AI/ML study group mentor.",
                    ),
                ),
                background_row(
                    "SHIPPED AI SYSTEMS",
                    P(
                        "Real-time 30+ fps INT8 edge super-resolution on PowerVR NNA/FPGA hardware (Imagination Technologies); multi-locale Gemini + OpenSearch RAG translation pipeline across 20+ locales (a major UK automotive manufacturer); hybrid vector/BM25 RAG and bilingual conversational AI systems (a Fortune 50 US automotive manufacturer); edge computer vision for clinical bacterial detection (a UK medical diagnostics company).",
                    ),
                ),
                background_row(
                    "FOUNDATIONS & HISTORY",
                    P(
                        "BSc (Hons) in Artificial Intelligence & Computer Science, University of Birmingham (2000; ",
                        A(
                            "cited thesis on evolutionary image processing",
                            href="/pdf/evolution-of-cellular-automata-for-image-processing-christopher-thomas.pdf",
                            target="_blank",
                            rel="noopener",
                            cls="inline-link",
                        ),
                        "), spanning symbolic NLP in Prolog (1998) and neural networks (1999). Over two decades of commercial software engineering, including permanent Technical Director leadership delivering UK Government (DfE, FSA) systems, alongside architecture work across FTSE 100 banking and European IT services.",
                    ),
                ),
                cls="highlight-list",
            ),
            P(
                "Writing featured by Jeremy Howard on fast.ai's ",
                A("SolveIt", href="https://solve.it.com/", target="_blank", rel="noopener", cls="inline-link"),
                " and highlighted by Eric Ries on Hacker News.",
                cls="community-note prose-width",
            ),
            id="background",
            cls="editorial-section",
        ),
        canonical_path="/",
        page_title_full="Chris Thomas - AI Engineer, Researcher & Technical Writer",
    )


def build_articles_index(posts):
    categories = []
    for p in posts:
        if p["category"] not in categories:
            categories.append(p["category"])

    filter_buttons = Div(
        Button("All", type="button", cls="filter-pill is-active", data_category="all"),
        *[
            Button(cat, type="button", cls="filter-pill", data_category=cat)
            for cat in categories
        ],
        cls="filter-bar",
        role="group",
        aria_label="Filter articles by topic",
    )

    years = []
    by_year = {}
    for p in posts:
        y = p["year"] or "Archive"
        if y not in by_year:
            years.append(y)
            by_year[y] = []
        by_year[y].append(p)

    year_sections = []
    for y in years:
        year_sections.append(
            Section(
                H2(y, cls="year-heading meta-mono"),
                Ul(
                    *[
                        Li(
                            Div(
                                Div(
                                    A(p["title"], href=p["url"], cls="post-list-title"),
                                    P(p["summary"], cls="post-list-summary") if p["summary"] else "",
                                    cls="post-list-main",
                                ),
                                Div(
                                    Span(p["category"], cls="meta-mono post-cat"),
                                    Span(p["date"], cls="meta-mono post-date"),
                                    cls="post-list-meta",
                                ),
                                cls="post-list-row",
                            ),
                            cls="post-list-item",
                            data_category=p["category"],
                        )
                        for p in by_year[y]
                    ],
                    cls="post-list",
                ),
                cls="year-group",
                data_year=y,
            )
        )

    filter_script = Script(
        NotStr(
            """
document.addEventListener('DOMContentLoaded', () => {
  const buttons = document.querySelectorAll('.filter-pill');
  const items = document.querySelectorAll('.post-list-item[data-category]');
  const groups = document.querySelectorAll('.year-group');
  const countEl = document.getElementById('post-count');
  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.category;
      buttons.forEach(b => b.classList.toggle('is-active', b === btn));
      let visible = 0;
      items.forEach(item => {
        const show = cat === 'all' || item.dataset.category === cat;
        item.style.display = show ? '' : 'none';
        if (show) visible++;
      });
      groups.forEach(g => {
        const anyVisible = Array.from(g.querySelectorAll('.post-list-item')).some(i => i.style.display !== 'none');
        g.style.display = anyVisible ? '' : 'none';
      });
      if (countEl) countEl.textContent = visible + (visible === 1 ? ' article' : ' articles');
    });
  });
});
"""
        )
    )

    return layout(
        "Articles",
        Section(
            P("CURATED TECHNICAL ESSAYS · 2019-2026", cls="meta-mono mb-2"),
            H1("Articles", cls="page-title"),
            P(
                "Long-form essays and empirical benchmarks on model architectures, embeddings, RAG, evaluation harnesses, and computer vision. ",
                Span(f"{len(posts)} articles", id="post-count", cls="meta-mono"),
                cls="section-intro prose-width mb-4",
            ),
            P(
                "For shorter learning-in-public notes, experiments, and reading reflections, see ",
                A(
                    "Lab Notes (microblog.christhomas.co.uk) ↗",
                    href=MICROBLOG_URL,
                    target="_blank",
                    rel="noopener",
                    cls="inline-link",
                ),
                ".",
                cls="microblog-callout prose-width mb-6",
            ),
            filter_buttons,
            cls="mb-8",
        ),
        *year_sections,
        filter_script,
        description="Curated technical articles by Chris Thomas on LLM architecture, embeddings, RAG, evaluation, diffusion models, and computer vision.",
        canonical_path="/articles/",
    )


def build_blog_redirect():
    target = "/articles/"
    canonical = f"{SITE_URL}{target}"
    return Html(
        Head(
            Meta(charset="utf-8"),
            Title("Articles - Chris Thomas"),
            Link(rel="canonical", href=canonical),
            Meta(http_equiv="refresh", content=f"0; url={target}"),
        ),
        Body(
            P(
                "Redirecting to ",
                A("Articles", href=target),
                "...",
            )
        ),
        lang="en",
    )


def build_post_page(p, prev_post, next_post):
    nav_links = []
    if prev_post:
        nav_links.append(
            Div(
                Span("Older", cls="meta-mono block mb-1"),
                A(prev_post["title"], href=prev_post["url"], cls="post-nav-link"),
                cls="post-nav-item",
            )
        )
    else:
        nav_links.append(Div(cls="post-nav-item"))

    if next_post:
        nav_links.append(
            Div(
                Span("Newer", cls="meta-mono block mb-1"),
                A(next_post["title"], href=next_post["url"], cls="post-nav-link"),
                cls="post-nav-item post-nav-next",
            )
        )

    return layout(
        p["title"],
        Article(
            P(
                A("All articles", href="/articles/", cls="back-link meta-mono"),
                cls="mb-6",
            ),
            Header(
                P(
                    f"{p['date']} · {p['category']} · {p['read_minutes']} min read",
                    cls="meta-mono mb-3",
                ),
                H1(p["title"], cls="article-title"),
                cls="article-header",
            ),
            Div(NotStr(p["html"]), cls="article-prose"),
            Aside(
                P(
                    Strong("Chris Thomas"),
                    " is a UK-based AI and software engineer writing about model architectures, computer vision, and independent research. Shorter notes live on ",
                    A(
                        "Lab Notes ↗",
                        href=MICROBLOG_URL,
                        target="_blank",
                        rel="noopener",
                        cls="inline-link",
                    ),
                    ".",
                    cls="author-note-text",
                ),
                cls="author-note",
            ),
            Nav(*nav_links, cls="post-nav", aria_label="Adjacent articles"),
            cls="prose-width",
        ),
        description=p["summary"] or p["title"],
        canonical_path=p["url"],
        canonical_url=p["canonical_url"],
    )


def build_404():
    return layout(
        "Page Not Found",
        Section(
            P("404", cls="meta-mono mb-3"),
            H1("Page not found.", cls="hero-title prose-width"),
            P(
                "The page you requested isn't at this URL. You can return to the homepage or browse the articles archive.",
                cls="hero-lead prose-width",
            ),
            Div(
                A("Homepage", href="/", cls="hero-link"),
                Span("·", cls="meta-mono"),
                A("Browse all articles", href="/articles/", cls="hero-link"),
                cls="hero-links",
            ),
            cls="section-hero",
        ),
        canonical_path="/404.html",
    )


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, DIST, dirs_exist_ok=True)

    # Prevent GitHub Pages Jekyll processing
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    posts = load_posts()

    # 1. Homepage
    write_html(DIST / "index.html", build_homepage(posts))

    # 2. Curated articles index at /articles/ + clean redirect stub at /blog/
    write_html(DIST / "articles" / "index.html", build_articles_index(posts))
    write_html(DIST / "blog" / "index.html", build_blog_redirect())

    # 3. Individual post pages at exact /blog/YYYY/MM/DD/<slug>/ paths
    for i, p in enumerate(posts):
        next_post = posts[i - 1] if i > 0 else None
        prev_post = posts[i + 1] if i + 1 < len(posts) else None
        out_path = DIST / p["url"].strip("/") / "index.html"
        write_html(out_path, build_post_page(p, prev_post, next_post))

    # 4. 404 page
    write_html(DIST / "404.html", build_404())

    # 5. RSS feed & XML sitemap
    build_rss(posts)
    build_sitemap(posts)
    print(f"Built {len(posts)} posts into {DIST}/")


if __name__ == "__main__":
    build()
