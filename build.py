"""Render the static pages with the Python standard library."""

import json
import re
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
DATA = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
SITE = DATA["site_url"].rstrip("/")
TEMPLATES = ROOT / "templates"


def render(template, **values):
    source = (TEMPLATES / template).read_text(encoding="utf-8")
    return re.sub(r"\{\{(\w+)\}\}", lambda match: values[match[1]], source)


def link(label, url):
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def entries(items, classes="items"):
    return f'<ul class="{classes}">\n' + "\n".join(items) + "\n</ul>"


def context(item):
    return " · ".join(item[key] for key in ("where", "date") if item.get(key))


def paper_row(paper, featured=False):
    title = escape(paper["title"])
    year = paper["year"]
    venue = escape(paper["venue"])
    citation = "" if featured else f'<p class="item-meta">{escape(paper["authors"])}</p>'
    note = f'<p class="item-meta">{escape(paper["note"])}</p>' if paper.get("note") and not featured else ""
    links = " ".join(link(label, url) for label, url in paper["links"].items())
    detail = ""
    if featured:
        title = link(paper["title"], f'./publications.html#{paper["id"]}')
    else:
        concepts = paper.get("concepts", [])
        diagram = entries((f"<li>{escape(part)}</li>" for part in concepts), "paper-concepts") if concepts else ""
        detail = (
            '<details class="paper-detail"><summary>About this work</summary>'
            f'<p>{escape(paper["description"])}</p>{diagram}</details>'
        )
    return (
        f'<li class="paper-row" id="{escape(paper["id"])}"><p class="item-meta">{year}</p>'
        f'<div><h3>{title}</h3>{citation}<p class="item-meta">{venue}</p>{note}'
        f'<div class="paper-links">{links}</div>{detail}</div></li>'
    )


def list_item(item):
    title = link(item["title"], item["url"]) if item.get("url") else escape(item["title"])
    description = f'<p class="item-meta">{escape(item["description"])}</p>' if item.get("description") else ""
    return f'<li><p class="item-meta">{escape(context(item))}</p><h4>{title}</h4>{description}</li>'


def cv_item(item):
    title = escape(item["title"])
    if item.get("url"):
        title = link(item["title"], item["url"])
    description = f'<p>{escape(item["description"])}</p>' if item.get("description") else ""
    where = f'<p class="item-meta">{escape(context(item))}</p>' if context(item) else ""
    return f'<li><h3>{title}</h3>{where}{description}</li>'


def section(title, body, css_class, anchor=None):
    section_id = f' id="{escape(anchor)}"' if anchor else ""
    return f'<section class="{css_class}"{section_id}><h2>{escape(title)}</h2>\n{body}\n</section>'


def cv_section(title, items, anchor=None):
    return section(title, entries(map(cv_item, items), "cv-list"), "cv-section", anchor)


def cv_paper(paper):
    citation = " ".join(filter(None, (paper["authors"] + ".", paper["venue"] + ".", paper.get("note"))))
    return {
        "title": paper["title"],
        "date": str(paper["year"]),
        "description": citation,
        "url": paper["links"].get("DOI", next(iter(paper["links"].values()))),
    }


def page(filename, title, description, content):
    home = filename == "index.html"
    metadata = ""
    if SITE:
        url = SITE + "/" + ("" if home else filename)
        metadata += f'<link rel="canonical" href="{escape(url)}">\n'
        metadata += f'  <meta property="og:url" content="{escape(url)}">\n'
        metadata += f'  <meta property="og:image" content="{escape(SITE)}/assets/michael-fernandez.webp">\n'
    if home:
        person = {
            "@type": "Person",
            "name": "Michael Fernandez",
            "alternateName": "Mikey Fernandez",
            "jobTitle": "Postdoctoral Associate",
            "affiliation": [
                {"@type": "Organization", "name": "MIT Media Lab"},
                {"@type": "Organization", "name": "Boston College"},
            ],
            "sameAs": [
                "https://www.media.mit.edu/people/mfernan/overview/",
                "https://www.linkedin.com/in/mikey-fernandez2/",
                "https://scholar.google.com/citations?user=qFChBkcAAAAJ&hl=en",
                "https://github.com/mikey-fernandez2",
            ],
        }
        if SITE:
            person.update(url=SITE + "/", image=SITE + "/assets/michael-fernandez.webp")
        schema = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": person}
        metadata += f'<script type="application/ld+json">{json.dumps(schema)}</script>'
    current = ' aria-current="page"'
    html = render(
        "layout.html", title=escape(title), description=escape(description),
        metadata=metadata, content=content, og_type="profile" if home else "website",
        current_home=current if home else "",
        current_publications=current if filename == "publications.html" else "",
        current_cv=current if filename == "cv.html" else "",
    )
    (OUT / filename).write_text(html, encoding="utf-8")


def main():
    if SITE and not re.fullmatch(r"https://[A-Za-z0-9.-]+(?::\d+)?(?:/[A-Za-z0-9._~-]+)*", SITE):
        raise ValueError("site_url must be an HTTPS site URL without a query string or fragment")

    papers = DATA["publications"]
    talks = DATA["talks"]
    cv = DATA["cv"]
    thesis_links = {
        paper["id"]: next(iter(paper["links"].values()))
        for paper in papers if paper["type"] == "Theses"
    }
    groups = {}
    for paper in papers:
        groups.setdefault(paper["type"], []).append(paper)

    page(
        "index.html", "Michael Fernandez | Biomechanics and Teaching",
        "Michael (Mikey) Fernandez teaches biomechanics at Boston College and studies bionic limbs as a postdoctoral associate in MIT Media Lab’s Biomechatronics Group.",
        render(
            "home.html",
            dissertation_url=escape(thesis_links["phd-dissertation"]),
            dissertation_format=(
                ' <span class="file-type">(PDF, 72 MB)</span>'
                if thesis_links["phd-dissertation"].startswith("./") else ""
            ),
            masters_thesis_url=escape(thesis_links["masters-thesis"]),
            featured_papers=entries((paper_row(paper, featured=True) for paper in papers if paper.get("featured"))),
            featured_talks=entries(list_item(talk) for talk in talks if talk.get("featured")),
            press=entries(map(list_item, DATA["press"])),
        ),
    )
    page(
        "publications.html", "Publications | Michael Fernandez",
        "Research by Michael F. Fernandez on neural interfaces, prosthesis control, and biomechanics.",
        render("publications.html", publication_sections="\n".join(
            section(category, entries(map(paper_row, group), "publication-list"), "publication-group")
            for category, group in groups.items()
        )),
    )
    page(
        "cv.html", "Curriculum vitae | Michael Fernandez",
        "Curriculum vitae of Michael F. Fernandez, including research, publications, teaching, and talks.",
        render(
            "cv.html",
            cv_appointments=cv_section("Appointments & research experience", cv["Appointments & research experience"]),
            cv_education=cv_section("Education", cv["Education"]),
            cv_publications=cv_section("Publications, theses & other work", map(cv_paper, papers), anchor="publications"),
            cv_teaching=cv_section("Teaching", cv["Teaching"], anchor="teaching"),
            cv_outreach=cv_section("Outreach and guest lectures", cv["Outreach and guest lectures"], anchor="outreach"),
            cv_talks=cv_section("Research talks & presentations", talks, anchor="talks"),
            cv_projects=cv_section("Engineering projects", cv["Engineering projects"]),
            cv_honors=cv_section("Honors & fellowships", cv["Honors & fellowships"]),
            cv_service=cv_section("Service & leadership", cv["Service & leadership"]),
            cv_skills=cv_section("Technical skills", cv["Technical skills"]),
        ),
    )
    page(
        "walking-the-manifold.html", "Walking the Manifold | Michael Fernandez",
        "An MIT 6.7960 course project by Michael Fernandez and Jessica Rosendorf on using motion capture to model how people walk with a below-knee prosthesis.",
        render("walking-the-manifold.html"),
    )
    sitemap = OUT / "sitemap.xml"
    if SITE:
        paths = ("/", "/publications.html", "/cv.html", "/walking-the-manifold.html")
        locations = (xml_escape(SITE + path) for path in paths)
        sitemap.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{url}</loc></url>\n" for url in locations)
            + "</urlset>\n",
            encoding="utf-8",
        )
    else:
        sitemap.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
