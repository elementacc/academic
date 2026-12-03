"""Generate Research / Teaching / Practice single-project pages (mosaic layout).

Usage: python3 -I build.py <between-systems dir>
"""
import json, math, os, random, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frame

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SVGS = json.load(open(os.path.join(HERE, "svgs.json")))
FIG_DIR = os.path.join(HERE, "figures")
# figure shown in the right-hand column of each project page: (file, number, caption)
PROJECT_FIGS = [("01-drawing-in-air", 1, "Drawing in air"), ("02-headset", 2, "Headset"),
                ("05-axes", 5, "Perception, action, interface"), ("03-signal", 3, "Signal")]
def fig(i):
    f, n, cap = PROJECTS[i].get("fig") or PROJECT_FIGS[i]
    svg = open(os.path.join(FIG_DIR, f + ".svg")).read()
    return f'{svg}<p class="doodle__cap">Fig {n}: {cap}</p>' 

PROJECTS = [
    dict(slug="01-vr-sketching", no="01", title="VR Sketching", svg=0,
         area="PhD Thesis Research", type="Longitudinal study",
         filters=["Spatial interaction", "Embodied Interfaces"],
         lead="How are spatial relationships made when there is no surface to draw on?",
         short="Immersive 3D sketching examined through interaction traces, construction sequences, movement, and participants’ reflections.",
         detail="A longitudinal study of spatial drawing in immersive VR. The research follows how people establish relationships between shapes, viewpoints and body movement when sketching without a physical page or fixed construction procedure.",
         status="Participants drawing in VR during the study sessions, the OpenBrush interface, and sketches from the sessions.",
         axis=True,
         media=dict(
             dir="../media/vr",
             figure=("sketch-grid.jpg", "Sixteen VR sketches from the study sessions: circle, cube, pyramid, sphere"),
             figure_contain=True,
             thumbs=[("session-01.jpg", "Participant drawing upwards in VR"),
                     ("session-02.jpg", "Participant drawing in VR with both controllers"),
                     ("session-03.jpg", "Participant reaching up while sketching in VR"),
                     ("session-04.jpg", "Participant drawing with an extended arm in VR")],
             side=("openbrush.jpg", "A cube being drawn in OpenBrush"),
             stage=("openbrush.jpg", "A cube being drawn in OpenBrush"),
             tex_a=("session-01.jpg", "Participant drawing upwards in VR"),
             tex_b=("session-02.jpg", "Participant drawing in VR with both controllers"),
         )),
    dict(slug="02-speculative-realities-lab", no="02", svg=3, publication=True, practice=True, docs="speclab", title="Speculative Realities Lab",
         area="Science and Technology Studies (STS)", area_link="https://speculativerealitieslab.pubpub.org/", type="Research practice",
         filters=["Methods & Interfaces"],
         lead="Prototypes, methods, and experiments at the edges of emerging interfaces.",
         short="Exploring how speculative approaches can make unfamiliar technological possibilities tangible and discussable.",
         detail="Explorations through prototypes and speculative practices to develop questions about emerging computational environments and their relationships to human experience.",
         status="Documentation of VR sketching at the Kunstgewerbemuseum Berlin: drawing among the collection, in the headset and on paper, with sketch overlays by Maxime Le Calvé.",
         media=dict(
             dir="../media/speclab",
             figure=("museum-vr-01.jpg", "Printed sketch overlays from a museum VR sketching session"),
             thumbs=[("printed-sketches.jpg", "Printed VR sketches laid out on a table"),
                     ("kgm-12.jpg", "Colourful sketch of museum vessels on a clipboard"),
                     ("museum-vr-02.jpg", "VR sketch overlaid on a museum visitor"),
                     ("kgm-02.jpg", "Two participants drawing in VR")],
             stage=("printed-sketches.jpg", "Printed VR sketches laid out on a table"),
             tex_a=("kgm-13.jpg", "Drawing in VR beside a coral vitrine"),
             tex_b=("kgm-14.jpg", "Intervention »Wunderkammer«: more than human"),
         ),
         info_blocks=[
             ("Credits", "Photos: Kotryna Slapsinskaite, Maxime Le Calvé and workshop participants<br>Sketch overlays: Maxime Le Calvé"),
             ("Activities", "2025 · 3D Sketching for Neuroanatomical Learning, workshop, Charité, Berlin<br>2024 · <a href=\"https://more-than-human.eu/en/more-than-human-sketching1/\" target=\"_blank\" rel=\"noopener\">More-than-Human Sketching / Drawing as Digestion, Kunstgewerbemuseum, Berlin ↗</a><br>2023 · 3D Sketching for Neuroanatomical Learning, workshop, Charité, Berlin<br>2021–2022 · Subterranean Matters, Stretching Senses School, Matters of Activity / Tieranatomisches Theater, Berlin"),
         ],
         ),
    dict(slug="03-movement-based-research", no="03", title="Movement-based Interfaces",
         area="Software research", type="Ongoing, 2023–present",
         filters=["Spatial interaction", "Methods & Interfaces"],
         lead="Translating continuous movement qualities into discrete, programmable functions for an immersive drawing interface.",
         short="Input design can do more with movement qualities and the whole body than classic hand controllers allow. Building interfaces around how people move, not only where their hands are, opens immersive tools to richer and more varied ways of interacting.",
         detail="Body-Sketch is an ongoing system development that creates a working software application for an immersive 3D drawing interface. Users interact through a wide range of motion inputs, from subtle hand gestures to full-body interaction. This broadens input modalities and the accessibility of 3D drawing technology across fields.",
         status="Interface screenshots, posters and reference material.",
         fig=("05-axes", 5, "Perception, action, interface"),
         diagram=True,
         feature=True,
         docs="movement",
         archive_link=True,
         media=dict(
             dir="media/movement",
             figure=("input-icons.jpg", "Input modalities: foot, eye, full body, head, hand"),
             figure_contain=True,
             thumbs=[("ui-finger-drawing.png", "Body-Sketch UI: setting countdowns for finger drawing"),
                     ("dynamic-brushes.png", "Dynamic brushes: width and colour follow movement velocity"),
                     ("eye-drawing.png", "Eye drawing: gaze as a drawing cursor")],
             stage=("ui-finger-drawing.png", "Body-Sketch UI — draw with your fingers"),
             tall=("ref-trisha-brown.jpg", "Trisha Brown, “It’s a Draw/Live Feed” (2003)"),
             tex_a=("poster-concept.jpg", "Body/Sketch poster: concept and development"),
             tex_b=("poster-features.jpg", "Body/Sketch poster: features"),
         ),
         detail_blocks=[
             ("About the study", None),
             ("Objectives", "The software translates continuous movement qualities into discrete coded functions for an immersive drawing interface. Though the applied use case is drawing, the concept can be expanded to other applications."),
         ],
         info_blocks=[
             ("References", "Trisha Brown, “It’s a Draw/Live Feed” (2003)"),
             ("Credits", "Designed and developed by students of HTW University of Applied Sciences Berlin, IKG (Informatik in Kultur und Gesundheit), 2023–2026. Concept and supervision by the author of this archive."),
         ]),
    dict(slug="04-subcortical-matters", no="04", title="Subcortical Matters", practice=True,
         area="Scientific Visualization, Immersive Analytics", type="Collaborative work, Charité",
         filters=["Visualization", "Methods & Interfaces"],
         lead="Making complex anatomical information more navigable and interpretable.",
         short="Interdisciplinary work on visual interaction with complex scientific and neuroanatomical material across immersive and screen-based contexts.",
         detail="An interdisciplinary exploration of complex neuroanatomical representations and the different demands placed on immersive and screen-based visualization, navigation, and interaction.",
         status="Photographs from drawing sessions, VR sketching and visualisation work.",
         fig=("03-signal", 3, "Signal"),
         media=dict(
             dir="../media/subcortical",
             figure=("inside-brain.jpg", "Inside the brain: fibre tracts in an immersive visualisation"),
             thumbs=[("through-the-headset-01.jpg", "Brain model seen through the headset lens"),
                     ("through-the-headset-02.jpg", "Ventricles drawn in VR, seen through the lens"),
                     ("visualisation-01.jpg", "Fibre tractography on screen")],
             stage=("through-the-headset-01.jpg", "Brain structures in VR, seen through the headset lens"),
             side=("fibre-paper.jpg", "Fibre drawings on paper"),
             tall=("vr-session.jpg", "Group sketching session in VR"),
             tex_b=("lila-01.jpg", "Fibre tracts and voxel points in an immersive scene"),
         ),
         docs="subcortical"),
]

def crop(svg, vb, extra=""):
    return svg.replace('viewBox="0 0 400 400"', f'viewBox="{vb}"', 1).replace("<svg ", f"<svg {extra} ", 1)

def doodle(seed):
    """One continuous closed line, drawn like a hand scribble."""
    r = random.Random(seed)
    n = 9
    pts = []
    for i in range(n):
        a = i / n * math.tau
        rad = 60 + r.random() * 40
        pts.append((100 + math.cos(a) * rad, 100 + math.sin(a) * rad))
    # inner loop
    for i in range(5):
        a = -i / 5 * math.tau + 1.2
        rad = 18 + r.random() * 22
        pts.append((100 + math.cos(a) * rad + r.uniform(-8, 8), 95 + math.sin(a) * rad))
    pts.append(pts[0])
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts)):
        p0 = pts[i - 1]; p1 = pts[i]
        mx = (p0[0] + p1[0]) / 2; my = (p0[1] + p1[1]) / 2
        d += f" Q{p0[0]:.1f} {p0[1]:.1f} {mx:.1f} {my:.1f}"
    return (f'<svg viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" aria-hidden="true"><path d="{d}"/></svg>')

def texture(kind, seed):
    r = random.Random(seed)
    parts = []
    if kind == "dots":
        for y in range(10, 400, 18):
            for x in range(10, 400, 18):
                d = math.hypot(x - 230, y - 180)
                rad = max(0.4, 5.5 - d / 45 + r.uniform(-.6, .6))
                parts.append(f'<circle cx="{x}" cy="{y}" r="{rad:.2f}" fill="currentColor"/>')
    elif kind == "contour":
        for k in range(1, 26):
            pts = []
            for i in range(0, 73):
                a = i / 72 * math.tau
                rad = k * 9 + 10 * math.sin(a * 3 + k * .35) + 6 * math.cos(a * 2 - k * .2)
                pts.append(f"{200 + math.cos(a) * rad:.1f},{200 + math.sin(a) * rad * .8:.1f}")
            parts.append(f'<polyline points="{" ".join(pts)}" stroke="currentColor" stroke-width=".8" fill="none" opacity="{1 - k / 30:.2f}"/>')
    elif kind == "hatch":
        for i in range(-400, 800, 7):
            wob = r.uniform(-3, 3)
            parts.append(f'<line x1="{i}" y1="0" x2="{i + 400 + wob}" y2="400" stroke="currentColor" stroke-width=".7"/>')
        parts.append('<circle cx="200" cy="200" r="120" fill="var(--layer1Color)"/>')
        for i in range(-400, 800, 7):
            parts.append(f'<line x1="{i}" y1="400" x2="{i + 400}" y2="0" stroke="currentColor" stroke-width=".5" opacity=".5" clip-path="url(#c{seed})"/>')
        parts.insert(0, f'<defs><clipPath id="c{seed}"><circle cx="200" cy="200" r="120"/></clipPath></defs>')
    elif kind == "field":
        for y in range(14, 400, 22):
            for x in range(14, 400, 22):
                a = math.sin(x * .013 + seed) * 2 + math.cos(y * .017) * 2
                dx, dy = math.cos(a) * 8, math.sin(a) * 8
                parts.append(f'<line x1="{x - dx:.1f}" y1="{y - dy:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="currentColor" stroke-width=".9"/>')
    return (f'<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            + "".join(parts) + "</svg>")

TEXTURES = [("contour", "dots"), ("contour", "field"), ("dots", "hatch"), ("field", "hatch")]
CROPS = ["60 60 200 200", "160 120 180 180", "110 200 160 160"]


def diagram():
    """Axis diagram (fig. 01) for the movement project; lines draw in, labels fade in."""
    L = []
    def ln(x1, y1, x2, y2, cls, delay):
        L.append(f'<line class="dg-l {cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                 f'style="transform-origin:{x1}px {y1}px;transition-delay:{delay}s"/>')
    def tx(x, y, t, cls, delay, anchor="middle", size=None, rot=None):
        st = f"transition-delay:{delay}s" + (f";font-size:{size}px" if size else "")
        tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        L.append(f'<text class="dg-t {cls}" x="{x}" y="{y}" text-anchor="{anchor}"{tr} style="{st}">{t}</text>')
    # vertical axis
    tx(600, 62, "Body", "k", .05, size=58)
    ln(600, 82, 600, 292, "solid", .1)
    tx(600, 362, "Input", "k", .35, size=58)
    ln(600, 388, 600, 598, "solid", .3)
    tx(600, 668, "Code", "k", .55, size=58)
    # dotted: continuous -> discrete
    ln(70, 378, 548, 344, "dot", .6); ln(672, 336, 1128, 304, "dot", .75)
    tx(42, 380, "continuous", "k", .7, size=46, rot=-90)
    tx(1160, 300, "discrete", "k", .85, size=46, rot=90)
    # dashed grey to input modes
    ln(548, 372, 130, 628, "dash", .95); ln(652, 312, 1070, 66, "dash", 1.05)
    ln(636, 652, 1010, 652, "dash", 1.15)
    tx(18, 672, "Hand gesture", "g", 1.1, anchor="start", size=46)
    tx(1182, 54, "Eye drawing", "g", 1.2, anchor="end", size=46)
    tx(1182, 668, "Full body", "g", 1.3, anchor="end", size=46)
    # leaders
    ln(392, 282, 566, 330, "thin", 1.35); ln(632, 366, 700, 404, "thin", 1.45)
    tx(258, 262, "Movement", "k", 1.4, anchor="start", size=17); tx(258, 282, "qualities", "k", 1.4, anchor="start", size=17)
    tx(704, 422, "Body-Sketch", "k", 1.5, anchor="start", size=17); tx(704, 442, "immersive drawing", "k", 1.5, anchor="start", size=17)
    tx(548, 512, "fig. 01", "k it", 1.6, size=12)
    L.append('<circle class="dg-pulse" cx="600" cy="340" r="62"/>')
    return ('<svg class="dg" viewBox="0 0 1200 700" role="img" aria-label="Diagram: body movement as input, translated from continuous movement into discrete code; input modes eye drawing, hand gesture and full body.">'
            + "".join(L) + "</svg>")

MEDIA = json.load(open(os.path.join(HERE, "media.json")))

def feature_html():
    return ('<section class="feature" aria-labelledby="feat-h">'
        '<p class="feature__kicker">Revisiting the normative body/input</p>'
        '<h2 id="feat-h" class="feature__title">Eye-drawing: an inclusive and experimental feature</h2>'
        '<div class="feature__body"><div class="feature__text">'
        '<p>Eye Drawing introduces gaze as an input modality for immersive sketching. Instead of moving controllers to place strokes, the system translates the user’s eye movements into a drawing cursor. This enables hands-free or hybrid workflows, supports accessibility (reduced reliance on controllers), and expands embodied interaction beyond hand-based drawing.</p>'
        '<p>This approach aims to open the design of new tools towards inclusivity and out of standardized features, still keeping a user-centred path at its core.</p>'
        '</div><figure class="feature__img"><img src="media/movement/eye-drawing.png" alt="Eye drawing: gaze as a drawing cursor" loading="lazy"></figure></div></section>')


def publication_html():
    return ('<section class="feature pub" aria-labelledby="pub-h">'
        '<p class="feature__kicker">Publication</p>'
        '<h2 id="pub-h" class="feature__title pub__title">The Navigational Technè:<br>From Static Frames to Perpetual Motion</h2>'
        '<div class="feature__body pub__body"><figure class="feature__img pub__img"><img src="../media/speclab/materiality-01.jpg" alt="Book cover: Matters of Activity. Rethinking Materiality, Rethinking Knowledge" loading="lazy"></figure><div class="feature__text pub__text">'
        '<p>A contribution to the Speculative Realities Lab section of <em>Matters of Activity. Rethinking Materiality, Rethinking Knowledge</em>, edited by Claudia Mareis, Carolin Ott and Babette Werner (Birkhäuser, 2026), pp. 305–306.</p>'
        '<p class="pub__doi"><a href="https://doi.org/10.1515/9783035629774" target="_blank" rel="noopener">DOI: 10.1515/9783035629774 ↗</a></p>'
        '</div></div></section>')


def archive_link_html():
    return ('<section class="feature pub" aria-labelledby="arch-h">'
        '<p class="feature__kicker">Archive</p>'
        '<h2 id="arch-h" class="feature__title pub__title">Body-Sketch:<br>Movement-based Sketching Immersive Interface</h2>'
        '<div class="feature__body pub__body"><figure class="feature__img pub__img"><a href="https://elementa.cc/projects/mbi.html" target="_blank" rel="noopener"><img src="media/movement/archive-cover.jpg" alt="Line drawing from the Body-Sketch project" loading="lazy"></a></figure><div class="feature__text pub__text">'
        '<p>The earlier project archive of Body-Sketch on Elementa: concept, interface studies, dynamic brushes that change width and colour with movement velocity, and notes from the development since 2023.</p>'
        '<p class="pub__doi"><a href="https://elementa.cc/projects/mbi.html" target="_blank" rel="noopener">Open the archive ↗</a></p>'
        '</div></div></section>')


def axis_html():
    arrow = ('<svg class="axis__arrow" viewBox="0 0 48 48" aria-hidden="true"><path d="M8 26a16 16 0 0 1 30-8" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<path d="M39 9v10h-10" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<path d="M40 22a16 16 0 0 1-30 8" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<path d="M9 39V29h10" fill="none" stroke="currentColor" stroke-width="2"/></svg>')
    return ('<section class="diagram axis" aria-label="Figure: axis and space">'
        '<h2 class="bar">fig. 01 — Axis / space</h2>'
        f'<div class="axis__stage"><canvas id="axis-canvas" aria-label="Interactive figure: three intersecting planes and a sketched pyramid in a cube of space. Drag to turn the view."></canvas>{arrow}</div>'
        '<script src="../media/vr/axis.js" defer></script></section>')


def docs_html(cat):
    """Documentation blocks: header bar, short text, a justified row of 3-4 photos."""
    out = ['<section class="docs" aria-label="Documentation">']
    for n, blk in enumerate(MEDIA[cat], 1):
        imgs = "".join(
            f'<figure class="doc__img" style="--r:{im["r"]}"><img src="{im["src"] if im["src"].startswith("media/movement") else "../" + im["src"]}" alt="{html.escape(im["alt"])}" loading="lazy"></figure>'
            for im in blk["images"])
        out.append(
            f'<article class="doc{" doc--bw" if blk.get("bw") else ""}"><header class="doc__head bar"><span>Doc {n:02d} — {esc(blk["title"])}</span>'
            f'<span class="muted">{esc(blk["meta"])}</span></header>'
            f'<p class="doc__text">{blk.get("text_html") or esc(blk["text"])}</p><div class="doc__row">{imgs}</div>'
            + (f'<p class="doc__credit muted">{esc(blk["credit"])}</p>' if blk.get("credit") else "")
            + (f'<p class="doc__credit"><a href="{html.escape(blk["link"][1])}" target="_blank" rel="noopener">{esc(blk["link"][0])} ↗</a></p>' if blk.get("link") else "")
            + '</article>')
    out.append("</section>")
    return "".join(out)

CSS = open(os.path.join(HERE, "project.css")).read() + frame.CSS
JS = open(os.path.join(HERE, "project.js")).read()

def esc(t):
    return html.escape(t, quote=False)

def page(i, p):
    M = p.get("media")
    svg = SVGS[p["svg"]] if "svg" in p else ""
    def img(key, cap=True, fit=""):
        f, alt = M[key]
        c = f'<span class="tile__cap">{esc(alt)}</span>' if cap else ""
        return f'<img src="{M["dir"]}/{f}" alt="{html.escape(alt)}" loading="lazy"{fit}>{c}' 
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    t1, t2 = TEXTURES[p.get("svg", i) % len(TEXTURES)]
    proj_nav = "".join(
        f'<a href="{q["slug"]}.html" class="sel__item{" is-active" if q is p else ""}"'
        f'{" aria-current=\"page\"" if q is p else ""} title="{esc(q["title"])}">{q["no"]}</a>'
        for q in PROJECTS)
    if M:
        thumbs = "".join(
            f'<button class="thumb tile" data-src="{M["dir"]}/{f}" data-alt="{html.escape(alt)}" aria-label="Show: {html.escape(alt)}">'
            f'<img src="{M["dir"]}/{f}" alt="" loading="lazy"></button>'
            for f, alt in list(M["thumbs"]) + ([M["side"]] if "side" in M else []))
    else:
        thumbs = "".join(
            f'<button class="thumb tile" data-view="{c}" aria-label="Show detail {k + 1}">'
            f'{crop(svg, c)}</button>'
            for k, c in enumerate(CROPS + ["140 140 120 120"]))
    total = len(PROJECTS)
    FR_HEADER = frame.header("../")
    FR_TITLE = frame.title("../", 3 if p.get("practice") else 1, "Practice" if p.get("practice") else "Research", "index.html#research", esc(p["title"]))
    FR_FOOTER = frame.footer()
    vr_html = (axis_html() if p.get("axis") else "")
    docs_tail = archive_link_html() if p.get("archive_link") else ""
    docs = (publication_html() if p.get("publication") else "") + (feature_html() if p.get("feature") else "") + (docs_html(p["docs"]) if p.get("docs") else "")
    diagram_html = (f'<section class="diagram" aria-label="Diagram"><h2 class="bar">fig. 01 — Body as input</h2>'
                    f'<div class="diagram__frame">{diagram()}</div></section>') if p.get("diagram") else ""
    if M:
        figure_html = f'<div class="figure figure--img{" figure--contain" if M.get("figure_contain") else ""}">{img("figure", cap=False)}<p class="figure__cap">{esc(M["figure"][1])}</p></div>'
        stage_html = f'<p class="stage__caption">{esc(M["stage"][1])}</p><div class="stage__img" id="stage">{img("stage", cap=False)}</div>'
        strip_html = f'<div class="tile strip">{img("strip")}</div>' if "strip" in M else ""
        side_html = f'<div class="tile side__small">{img("side")}</div>' if "side" in M else ""
        tall_html = f'<div class="tile tile--tall texture">{img("tall")}</div>' if "tall" in M else ""
        texa_html = f'<div class="tile texture texture--a">{img("tex_a")}</div>' if "tex_a" in M else '<div class="texture texture--a texture--blank" aria-hidden="true"></div>'
        texb_html = f'<div class="tile texture texture--b">{img("tex_b")}</div>'
    else:
        figure_html = f'<div class="figure" aria-hidden="true">{crop(svg, "0 0 400 400", 'class="figure__svg"')}</div>'
        stage_html = f'<p class="stage__caption">{esc(p["title"])} — illustrative study {p["no"]}</p><div class="stage__svg" id="stage">{crop(svg, "0 0 400 400")}</div>'
        strip_html = ""
        side_html = f'<div class="tile side__small" aria-hidden="true">{crop(svg, "140 140 120 120")}</div>'
        tall_html = f'<div class="tile tile--tall texture" aria-hidden="true">{texture(t1, p.get("svg", i) * 7 + 1)}</div>'
        texa_html = f'<div class="tile texture texture--a" aria-hidden="true">{texture(t2, p.get("svg", i) * 7 + 2)}</div>'
        texb_html = f'<div class="tile texture texture--b" aria-hidden="true">{crop(svg, "40 40 320 320")}</div>'
    blocks = p.get("detail_blocks") or [("About the study", None), ("Visual status", "__status__")]
    def block(h, body):
        if body is None: body = esc(p["detail"])
        elif body == "__status__": body = f'<span class="muted">{esc(p["status"])}</span>'
        return f'<section class="block"><h2 class="bar">{esc(h)}</h2><div class="block__body"><p>{body}</p></div></section>'
    details_html = "\n          ".join(block(h, b) for h, b in blocks)
    extra = p.get("info_blocks")
    info_extra = ('<div class="info__pair">' + "".join(block(h, b) for h, b in extra) + '</div>') if extra else ""
    spec = "".join(f"<li>{esc(x)}</li>" for x in [
        p["title"], p["area"] + " — " + p["type"], " + ".join(p["filters"]),
        "Research / Teaching / Practice"])
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(p["title"])} | Research / Teaching / Practice</title>
  <meta name="description" content="{html.escape(p["short"])}" />
  <meta property="og:title" content="{html.escape(p["title"])} — Research / Teaching / Practice" />
  <meta property="og:description" content="{html.escape(p["lead"])}" />
  <link rel="preload" href="../fonts/UN_11ST_Regular.woff2" as="font" type="font/woff2" crossorigin />
  <style>
{CSS}
  </style>
</head>
<body class="light">
  {FR_HEADER}
  {FR_TITLE}
  <div class="mosaic">

    <!-- ============ Left half ============ -->
    <div class="half half--left">
      <div class="row row--top">
        {figure_html}
        <div class="thumbs">{thumbs}</div>
      </div>
      {strip_html}

      <div class="row row--info">
        {tall_html}
        <div class="info">
          <section class="block">
            <h1 class="bar">{esc(p["title"])}</h1>
            <div class="block__body">
              <p>{(f'<a href="{p["area_link"]}" target="_blank" rel="noopener">{esc(p["area"])} ↗</a>' if p.get("area_link") else esc(p["area"]))}<br>{esc(p["type"])}<br>{"<br>".join(esc(f) for f in p["filters"])}</p>
            </div>
          </section>
          <div class="info__pair">
            <section class="block">
              <h2 class="bar">Lead</h2>
              <div class="block__body"><p>{esc(p["lead"])}</p></div>
            </section>
            <section class="block">
              <h2 class="bar">Short description</h2>
              <div class="block__body"><p>{esc(p["short"])}</p></div>
            </section>
          </div>
          {info_extra}
        </div>
      </div>
    </div>

    <!-- ============ Right half ============ -->
    <div class="half half--right">
      <div class="row row--top">
        <div class="stage-col">
          <div class="stage tile">
            {stage_html}
          </div>
        </div>
        <div class="side">
          <a class="pill" href="{nxt["slug"]}.html" aria-label="Next project: {esc(nxt["title"])}"><span>Project</span><span>{p["no"]} →</span></a>
        </div>
      </div>

      <div class="row row--details">
        <div class="details">
          {details_html}
        </div>
        {texa_html}
        {texb_html}
      </div>
    </div>
  </div>

  {vr_html}
  {docs}
  {diagram_html}
  {docs_tail}

  {FR_FOOTER}

  <!-- ============ Sticky action bar ============ -->
  <div class="dock">
    <a class="dock__bar" href="{nxt["slug"]}.html">
      <span>Next project — {esc(nxt["title"])}</span><span>{nxt["no"]} →</span>
    </a>
    <a class="dock__back" href="../index.html#research">← All research</a>
  </div>

  <script>
{JS}
  </script>
</body>
</html>
"""

os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)
for i, p in enumerate(PROJECTS):
    path = os.path.join(OUT, "projects", p["slug"] + ".html")
    open(path, "w").write(page(i, p))
    print("wrote", path)
