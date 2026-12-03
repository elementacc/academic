"""SEO + agentic-search layer for the site.

Rewrites the <head> metadata of every page (title, description, canonical,
Open Graph, Twitter, JSON-LD) and writes robots.txt, sitemap.xml and llms.txt.
Run after build.py and bio_build.py:  python3 _build/seo.py <site_dir>
Change BASE if the site moves to another address.
"""
import json, os, re, sys, html, datetime

BASE = "https://paulina.elementa.cc"
NAME = "Paulina Greta Stefanovic"
EMAIL = "paulina@elementa.cc"
IMAGE = BASE + "/media/share.jpg"  # 1200x630, rendered from the homepage sketching animation
TODAY = datetime.date.today().isoformat()

PERSON = {
    "@type": "Person",
    "@id": BASE + "/#person",
    "name": NAME,
    "givenName": "Paulina Greta",
    "familyName": "Stefanovic",
    "alternateName": ["Paulina Stefanovic", "Paulina G. Stefanovic"],
    "url": BASE + "/",
    "email": "mailto:" + EMAIL,
    "image": IMAGE,
    "description": ("HCI researcher, lecturer and Ph.D. candidate in Berlin working on immersive sketching, "
                    "embodied cognition, movement-based and non-normative interfaces, and scientific visualization."),
    "jobTitle": ["Lecturer", "Researcher, Human–Computer Interaction", "Ph.D. candidate"],
    "worksFor": [
        {"@type": "CollegeOrUniversity", "name": "HTW Berlin – University of Applied Sciences", "url": "https://www.htw-berlin.de/"},
        {"@type": "ResearchOrganization", "name": "Speculative Realities Lab, Charité – Universitätsmedizin Berlin",
         "url": "https://speculativerealitieslab.pubpub.org/"},
    ],
    "affiliation": [
        {"@type": "ResearchOrganization", "name": "Cluster of Excellence »Matters of Activity. Image Space Material«",
         "url": "https://www.matters-of-activity.de/en/"},
        {"@type": "CollegeOrUniversity", "name": "Technische Universität Berlin", "url": "https://www.tu.berlin/"},
    ],
    "alumniOf": [
        {"@type": "CollegeOrUniversity", "name": "Sapienza University of Rome"},
        {"@type": "CollegeOrUniversity", "name": "IED Istituto Europeo di Design, Milan"},
    ],
    "homeLocation": {"@type": "Place", "name": "Berlin, Germany"},
    "knowsAbout": ["Human–computer interaction", "Immersive 3D sketching", "VR sketching", "Embodied cognition",
                   "Embodied interaction", "Natural user interfaces", "Movement-based interfaces", "Eye tracking",
                   "Gaze interaction", "Non-normative interfaces", "Inclusive interface design",
                   "Scientific visualization", "Immersive analytics", "Neurosurgical visualization",
                   "Phenomenology", "Micro-phenomenology", "Longitudinal studies", "Bodystorming"],
    "sameAs": ["https://movement-based-interfaces.xyz/"],
}

PUBLICATION = {
    "@type": "Chapter",
    "name": "The Navigational Technè: From Static Frames to Perpetual Motion",
    "author": {"@id": BASE + "/#person"},
    "isPartOf": {"@type": "Book", "name": "Matters of Activity. Rethinking Materiality, Rethinking Knowledge",
                 "editor": ["Claudia Mareis", "Carolin Ott", "Babette Werner"],
                 "publisher": {"@type": "Organization", "name": "Birkhäuser"}, "datePublished": "2026"},
    "pagination": "305–306",
    "sameAs": "https://doi.org/10.1515/9783035629774",
}

PROJECTS = {
    "projects/01-vr-sketching.html": ("VR Sketching",
        "A longitudinal study of immersive 3D VR sketching by Paulina Greta Stefanovic: how people build spatial references through movement when drawing without a page."),
    "projects/02-speculative-realities-lab.html": ("Speculative Realities Lab",
        "Paulina Greta Stefanovic at the Speculative Realities Lab (Charité, Matters of Activity): VR sketching workshops, museum interventions and the chapter “The Navigational Technè”."),
    "projects/03-movement-based-research.html": ("Movement-based Interfaces",
        "Body-Sketch and movement-based interfaces by Paulina Greta Stefanovic: hand gestures, full-body movement and eye drawing as inputs for immersive 3D sketching."),
    "projects/04-subcortical-matters.html": ("Subcortical Matters",
        "Subcortical Matters by Paulina Greta Stefanovic: neuroanatomical visualization, VR sketching of brain structures and immersive analytics with Charité."),
}

PAGES = {
    "index.html": (f"{NAME} | HCI Research, Teaching and Practice",
        f"{NAME} is an HCI researcher, lecturer at HTW Berlin and Ph.D. candidate at TU Berlin working on immersive sketching, embodied cognition, movement-based interfaces and scientific visualization.",
        "website"),
    "bio.html": (f"Bio | {NAME}",
        f"Bio of {NAME}: lecturer at HTW Berlin, HCI researcher at the Speculative Realities Lab (Charité, Matters of Activity) and Ph.D. candidate at TU Berlin. Exhibitions, teaching, education and publication.",
        "profile"),
    "reflections.html": (f"Reflections | {NAME}",
        f"Reflections by {NAME} on interaction, embodied perception and how interfaces shape the ways we see.",
        "article"),
}
for path, (t, d) in PROJECTS.items():
    PAGES[path] = (f"{t} | {NAME}", d, "article")


def url_of(path):
    return BASE + "/" + ("" if path == "index.html" else path)


def jsonld(path, title, desc):
    url = url_of(path)
    graph = [dict(PERSON)] if path in ("index.html", "bio.html") else []
    if path == "index.html":
        graph.append({"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": NAME,
                      "author": {"@id": BASE + "/#person"}, "inLanguage": "en"})
    elif path == "bio.html":
        graph.append({"@type": "ProfilePage", "url": url, "name": title, "mainEntity": {"@id": BASE + "/#person"}})
        graph.append(PUBLICATION)
    elif path in PROJECTS:
        graph.append({"@type": ["CreativeWork", "ResearchProject"], "url": url, "name": PROJECTS[path][0],
                      "description": desc, "creator": {"@id": BASE + "/#person"},
                      "author": {"@type": "Person", "@id": BASE + "/#person", "name": NAME}})
        if "speculative" in path:
            graph.append(PUBLICATION)
    else:
        graph.append({"@type": "Article", "url": url, "headline": title, "description": desc,
                      "author": {"@type": "Person", "@id": BASE + "/#person", "name": NAME}})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def head_block(path, title, desc, kind):
    e = html.escape
    url = url_of(path)
    return (f'<title>{e(title)}</title>\n'
            f'  <link rel="icon" href="/favicon.ico" sizes="any" />\n'
            f'  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />\n'
            f'  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />\n'
            f'  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />\n'
            f'  <meta name="description" content="{e(desc)}" />\n'
            f'  <meta name="author" content="{NAME}" />\n'
            f'  <meta name="robots" content="index, follow, max-image-preview:large" />\n'
            f'  <link rel="canonical" href="{url}" />\n'
            f'  <meta property="og:type" content="{"profile" if kind == "profile" else kind}" />\n'
            f'  <meta property="og:site_name" content="{NAME}" />\n'
            f'  <meta property="og:title" content="{e(title)}" />\n'
            f'  <meta property="og:description" content="{e(desc)}" />\n'
            f'  <meta property="og:url" content="{url}" />\n'
            f'  <meta property="og:image" content="{IMAGE}" />\n'
            f'  <meta property="og:image:width" content="1200" />\n'
            f'  <meta property="og:image:height" content="630" />\n'
            f'  <meta property="og:image:alt" content="Lines drawn in space: 3D sketch strokes in motion" />\n'
            f'  <meta property="og:locale" content="en_GB" />\n'
            + (f'  <meta property="profile:first_name" content="Paulina Greta" />\n'
               f'  <meta property="profile:last_name" content="Stefanovic" />\n' if kind == "profile" else "")
            + f'  <meta name="twitter:card" content="summary_large_image" />\n'
            f'  <meta name="twitter:title" content="{e(title)}" />\n'
            f'  <meta name="twitter:description" content="{e(desc)}" />\n'
            f'  <meta name="twitter:image" content="{IMAGE}" />\n'
            f'  <link rel="alternate" type="text/plain" title="LLM summary" href="{BASE}/llms.txt" />\n'
            f'  <script type="application/ld+json" id="seo-ld">\n{jsonld(path, title, desc)}\n  </script>')


STRIP = [r'\s*<title>.*?</title>', r'\s*<meta name="(description|author|robots|twitter:[^"]+)"[^>]*>',
         r'\s*<meta property="(og|profile):[^"]+"[^>]*>', r'\s*<link rel="(canonical|alternate|icon|apple-touch-icon)"[^>]*>',
         r'\s*<script type="application/ld\+json"[^>]*>.*?</script>']


def patch(site):
    for path, (title, desc, kind) in PAGES.items():
        f = os.path.join(site, path)
        s = open(f).read()
        for pat in STRIP:
            s = re.sub(pat, "", s, flags=re.S)
        s = s.replace('<meta name="viewport" content="width=device-width, initial-scale=1" />',
                      '<meta name="viewport" content="width=device-width, initial-scale=1" />\n  ' + head_block(path, title, desc, kind), 1)
        assert '<link rel="canonical"' in s, path
        open(f, "w").write(s)

    open(os.path.join(site, "robots.txt"), "w").write(
        "# Search engines and AI / agentic search crawlers are welcome.\n"
        "User-agent: *\nAllow: /\n\n"
        + "".join(f"User-agent: {a}\nAllow: /\n\n" for a in
                  ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User",
                   "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended"])
        + f"Sitemap: {BASE}/sitemap.xml\n")

    urls = "".join(f"  <url><loc>{url_of(p)}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in PAGES)
    open(os.path.join(site, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + urls + "</urlset>\n")

    proj = "\n".join(f"- [{t}]({url_of(p)}): {d}" for p, (t, d) in PROJECTS.items())
    open(os.path.join(site, "llms.txt"), "w").write(f"""# {NAME}

> {NAME} is a human–computer interaction (HCI) researcher, lecturer and Ph.D. candidate based in Berlin. Her work examines how interactive technologies shape the ways people perceive, think and move, with a focus on immersive 3D sketching, embodied cognition, movement-based and non-normative interfaces, and scientific visualization.

- Lecturer, HTW Berlin (Applied Informatics; Industrial Design)
- Researcher, HCI: Speculative Realities Lab, Charité and Cluster of Excellence »Matters of Activity. Image Space Material«
- Ph.D. candidate, Human–Computer Interaction, TU Berlin (expected 2027): longitudinal study of 3D VR sketching behaviour in immersive virtual environments
- Contact: {EMAIL}

## Pages

- [Home]({BASE}/): research, teaching and practice overview, student project archive and courses
- [Bio]({BASE}/bio.html): profile, focus, exhibitions, teaching, education and publication
- [Reflections]({BASE}/reflections.html): texts on interaction and embodied perception

## Projects

{proj}

## Publication

- “The Navigational Technè: From Static Frames to Perpetual Motion”, in *Matters of Activity. Rethinking Materiality, Rethinking Knowledge*, eds. Claudia Mareis, Carolin Ott and Babette Werner (Birkhäuser, 2026), pp. 305–306. https://doi.org/10.1515/9783035629774

## Related

- [Movement and Embodied Interfaces Archive](https://movement-based-interfaces.xyz/)
- [Speculative Realities Lab](https://speculativerealitieslab.pubpub.org/)
""")
    print("seo: patched", len(PAGES), "pages; wrote robots.txt, sitemap.xml, llms.txt")


if __name__ == "__main__":
    patch(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
