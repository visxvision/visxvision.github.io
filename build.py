#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Static site generator for visxvision.com.

    python3 build.py

Reads content.py and writes index.html, archive.html, events/*.html and the
decorative assets. Everything it emits is plain HTML that GitHub Pages can
serve directly; there is no runtime dependency.
"""

import html
import os
import random
import re

from content import (ABOUT_GOALS, ABOUT_SERIES, ADVISORS, AFFILIATED,
                     CURRENT_SLUG, EVENTS, HISTORY, ORGANIZERS, PAST_AFFILIATED,
                     PAST_ORGANIZERS, RESEARCH_CONTACT, RESEARCH_MORE_URL,
                     RESEARCH_PAST, RESEARCH_PROCEEDINGS, RESEARCH_RECENT, SITE)

ROOT = os.path.dirname(os.path.abspath(__file__))
YEAR_ORDER = sorted(EVENTS, key=lambda e: (e["date_iso"], e["slug"]))
CURRENT = next(e for e in EVENTS if e["slug"] == CURRENT_SLUG)

SERIES_NAME = {"VIS": "IEEE VIS", "VSS": "VSS", "OPAM": "OPAM"}
SERIES_BADGE = {"VIS": "VIS", "VSS": "VSS", "OPAM": "OPAM"}


# ---------------------------------------------------------------- utilities

def esc(s):
    return html.escape(str(s), quote=False)


def initials(name):
    parts = [p for p in re.split(r"\s+", name.strip()) if p]
    parts = [p for p in parts if p[0].isalpha()]
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or "section"


def rel(prefix, path):
    return prefix + path


ICON = {
    "cal": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
           '<rect x="2" y="3.2" width="12" height="10.8" rx="1.6" stroke="currentColor" stroke-width="1.2"/>'
           '<path d="M2 6.6h12M5.4 1.8v2.6M10.6 1.8v2.6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></svg>',
    "clock": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
             '<circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.2"/>'
             '<path d="M8 4.6V8l2.4 1.6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></svg>',
    "pin": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
           '<path d="M8 14.2s4.6-4.3 4.6-7.5A4.6 4.6 0 0 0 3.4 6.7c0 3.2 4.6 7.5 4.6 7.5Z" stroke="currentColor" stroke-width="1.2"/>'
           '<circle cx="8" cy="6.6" r="1.7" stroke="currentColor" stroke-width="1.2"/></svg>',
}

MARK = (
    '<img src="assets/img/favicon.png" alt="Logo of VisXVision workshop" width="34" height="26" viewBox="0 0 28 28" aria-hidden="true">'
)


# ------------------------------------------------------------------ chrome

def head(title, desc, prefix, canonical, extra_ld=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c1428">
<link rel="icon" href="{prefix}assets/img/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
{extra_ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(prefix, active=""):
    def a(href, label, key):
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="{prefix}index.html">{MARK}<span class="wordmark">Vis<span class="x">&times;</span>Vision</span></a>
    <nav class="nav-links" aria-label="Primary">
      {a(prefix + "index.html", '<span class="nav-long">Current edition</span><span class="nav-short">Current</span>', "home")}
      {a(prefix + "archive.html", "Archive", "archive")}
      {a(prefix + "about.html", "About", "about")}
      {a(prefix + "research.html", "Research", "research")}
      <a class="nav-cta" href="{prefix}index.html#cfp">Call for Papers</a>
    </nav>
  </div>
</header>
"""


def footer(prefix):
    ordered = list(reversed(YEAR_ORDER))
    half = (len(ordered) + 1) // 2
    cols = []
    for chunk in (ordered[:half], ordered[half:]):
        items = "".join(
            f'<li><a href="{page_url(ev, prefix)}">'
            f'<span class="y">{ev["year"]}</span>'
            f'<span>{SERIES_NAME[ev["series"]]}</span></a></li>'
            for ev in chunk
        )
        cols.append(f'<ul class="footer-editions">{items}</ul>')
    editions = "".join(cols)
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="brand">{MARK}<span class="wordmark">Vis<span class="x">&times;</span>Vision</span></div>
        <p>A workshop series on the intersection of vision science and data
           visualization, held with IEEE VIS, the Vision Sciences Society, and OPAM.</p>
        <p><a href="{SITE['research_url']}">Relevant publications</a> &nbsp;·&nbsp;
           <a href="{SITE['twitter']}">@visxvision</a></p>
      </div>
      <div>
        <h4>All editions</h4>
        <div class="footer-edition-cols">
        {editions}
        </div>
      </div>
    </div>
    <div class="footer-base">
      <span>&copy; {CURRENT['year']} VisXVision organizers. Built as a static site for GitHub Pages.</span>
      <span>{SITE['domain']}</span>
    </div>
  </div>
</footer>
</body>
</html>
"""


def page_url(ev, prefix):
    """The URL of an edition's page. The current edition lives at the site root."""
    if ev["slug"] == CURRENT_SLUG:
        return prefix + "index.html"
    return f'{prefix}events/{ev["slug"]}.html'


def hero(ev, is_current):
    pills = [
        f'<span class="pill pill-{ev["series"].lower()}">{SERIES_BADGE[ev["series"]]} '
        f'{ev["year"]}</span>'
    ]
    if is_current:
        pills.append('<span class="pill pill-current">Current edition</span>')
    else:
        pills.append(f'<span class="pill pill-archive">{esc(ev["edition"])}</span>')

    meta = [f'<span>{ICON["cal"]}<strong>{esc(ev["date"])}</strong></span>']
    if ev.get("time"):
        meta.append(f'<span>{ICON["clock"]}{esc(ev["time"])}</span>')
    place = ev.get("room")
    if place:
        meta.append(f'<span>{ICON["pin"]}{esc(place)}</span>')
    meta.append(f'<span>{ICON["pin"]}{esc(ev["location"])}</span>')

    cta = ""
    if is_current:
        buttons = ['<a class="btn btn-solid" href="#program">Program</a>',
                   '<a class="btn btn-line" href="#cfp">Call for papers</a>']
        if ev.get("ics"):
            buttons.append(
                f'<a class="btn btn-quiet" href="{esc(ev["ics"])}">Add to calendar</a>'
            )
        cta = f'<div class="hero-cta">{"".join(buttons)}</div>'

    return f"""<section class="hero">
  <div class="hero-dots" aria-hidden="true"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap">
    <div class="hero-inner">
      <div class="hero-top">
        {"".join(pills)}
      </div>
      <h1>{esc(ev["name"])}</h1>
      <p class="lede">{ev["theme"]}</p>
      <div class="hero-meta">
        {"".join(meta)}
      </div>
      {cta}
    </div>
  </div>
</section>
"""


# ---------------------------------------------------------------- sections

def sec_about(ev, is_current, prefix=""):
    if is_current:
        body = "".join(f"<p>{p}</p>" for p in ABOUT_SERIES)
        goals = "".join(
            f"<li><b>{esc(t)}</b><span>{esc(d)}</span></li>" for t, d in ABOUT_GOALS
        )
        return f"""<section class="sec" id="about">
  <p class="eyebrow">About the series</p>
  <h2>What VisXVision is, and why it exists</h2>
  {body}
  <h3>What we are trying to do</h3>
  <ul class="goals">
    {goals}
  </ul>
  <p class="sec-more"><a href="{prefix}about.html">The full history, and everyone involved &rarr;</a></p>
</section>"""
    body = "".join(f"<p>{p}</p>" for p in ev.get("about", []))
    return f"""<section class="sec" id="about">
  <p class="eyebrow">Overview</p>
  <h2>About this edition</h2>
  {body}
</section>"""


def redundant_role(role, heading):
    r = role.lower().replace("speaker", "speakers").strip()
    h = heading.lower().strip()
    return r == h or r in h


def person_block(p, feature=False, heading=""):
    link_open = f'<a href="{p["link"]}">' if p.get("link") else ""
    link_close = "</a>" if p.get("link") else ""
    show_role = p.get("role") and not redundant_role(p["role"], heading)
    role = f'<div class="role">{esc(p["role"])}</div>' if show_role else ""
    tt = ""
    if p.get("talk_title"):
        tt = f'<p class="tt">&ldquo;{p["talk_title"]}&rdquo;</p>'
    bios = "".join(f"<p>{b}</p>" for b in p.get("bio", []))
    body_inner = tt + bios
    if p.get("abstract"):
        body_inner += (
            '<p class="abstract-label">Abstract</p>'
            f'<p>{p["abstract"]}</p>'
        )
    body = f'<div class="body">{body_inner}</div>' if body_inner else ""
    return f"""<article class="person">
  <div class="person-head">
    <div class="mono" aria-hidden="true">{initials(p["name"])}</div>
    <div>
      {role}
      <h3>{link_open}{esc(p["name"])}{link_close}</h3>
      <div class="who">{esc(p["affil"])}</div>
    </div>
  </div>
  {body}
</article>"""


def mini_grid(items):
    cells = []
    for p in items:
        href = p.get("link") or p.get("url")
        name = f'<a href="{href}">{esc(p["name"])}</a>' if href else esc(p["name"])
        affil = p.get("affil")
        affil_html = f'<div class="a">{esc(affil)}</div>' if affil else ""
        cells.append(
            f'<div class="mini">'
            f'<div class="mono" aria-hidden="true">{initials(p["name"])}</div>'
            f'<div><div class="n">{name}</div>{affil_html}</div></div>'
        )
    return f'<div class="mini-grid">{"".join(cells)}</div>'


def sec_people(group, sid, feature=False):
    if group.get("compact"):
        inner = mini_grid(group["items"])
    else:
        people = "".join(person_block(p, heading=group["heading"]) for p in group["items"])
        inner = f'<div class="people">{people}</div>'
        if feature:
            inner = f'<div class="feature"><div class="people">{people}</div></div>'
    sub = f'<p class="sub">{group["sub"]}</p>' if group.get("sub") else ""
    eyebrow = group.get("eyebrow", "Speakers")
    return f"""<section class="sec" id="{sid}">
  <p class="eyebrow">{esc(eyebrow)}</p>
  <h2>{esc(group["heading"])}</h2>
  {sub}
  {inner}
</section>"""


def talk_list(items):
    rows = []
    for t in items:
        parts = [f'<span class="t">{esc(t["title"])}</span>']
        if t.get("authors"):
            aff = (f' <span style="color:#949ca8">· {esc(t["affil"])}</span>'
                   if t.get("affil") else "")
            parts.append(f'<span class="a">{esc(t["authors"])}{aff}</span>')
        elif t.get("affil"):
            parts.append(f'<span class="a">{esc(t["affil"])}</span>')
        if t.get("note"):
            parts.append(f'<span class="n">{esc(t["note"])}</span>')
        rows.append(f"<li>{''.join(parts)}</li>")
    return f'<ol class="talks">{"".join(rows)}</ol>' if rows else ""


def sec_program(ev):
    """Program section. A single talk group becomes the section heading itself."""
    groups = ev.get("talks") or []
    if not groups:
        return ""

    if len(groups) == 1:
        g = groups[0]
        when = f'<span class="when">{g["sub"]}</span>' if g.get("sub") else ""
        note = f'<p class="note">{g["note"]}</p>' if g.get("note") else ""
        return (
            '<section class="sec" id="program">'
            '<p class="eyebrow">Program</p>'
            f'<h2>{esc(g["heading"])}</h2>'
            f'<div class="talkgroup-head">{when}</div>'
            f"{note}{talk_list(g.get('items') or [])}"
            "</section>"
        )

    out = [
        '<section class="sec" id="program">',
        '<p class="eyebrow">Program</p>',
        "<h2>Papers and lightning talks</h2>",
    ]
    for g in groups:
        when = f'<span class="when">{g["sub"]}</span>' if g.get("sub") else ""
        note = f'<p class="note">{g["note"]}</p>' if g.get("note") else ""
        out.append(
            f'<div class="talkgroup">'
            f'<div class="talkgroup-head"><h3>{esc(g["heading"])}</h3>{when}</div>'
            f"{note}{talk_list(g.get('items') or [])}</div>"
        )
    out.append("</section>")
    return "".join(out)


def sec_schedule(ev):
    s = ev.get("schedule")
    if not s:
        return ""
    rows = []
    for r in s["rows"]:
        kind = r.get("kind", "")
        cls = f' class="k-{kind}"' if kind else ""
        rows.append(
            f'<tr{cls}><td class="time">{esc(r["time"])}</td><td>{r["what"]}</td></tr>'
        )
    return f"""<section class="sec" id="schedule">
  <p class="eyebrow">Schedule</p>
  <h2>{esc(s["heading"])}</h2>
  <p class="sub">{s["caption"]}</p>
  <div class="table-wrap">
    <table class="sched">
      <thead><tr><th scope="col">Time</th><th scope="col">Session</th></tr></thead>
      <tbody>
        {"".join(rows)}
      </tbody>
    </table>
  </div>
</section>"""


def sec_cfp(ev):
    c = ev.get("cfp")
    if not c:
        return ""
    intro = "".join(f"<p>{p}</p>" for p in c.get("intro", []))
    dates = "".join(
        f'<li><span class="k">{esc(k)}</span><span class="v">{esc(v)}</span></li>'
        for k, v in c.get("dates", [])
    )
    dates_block = (
        f'<h3>Important dates</h3><ul class="dates">{dates}</ul>' if dates else ""
    )
    types = []
    for t in c.get("types", []):
        topics = "".join(f"<li>{esc(x)}</li>" for x in t.get("topics", []))
        topics_block = f'<ul class="topics">{topics}</ul>' if topics else ""
        types.append(
            f'<div class="cfp-box"><h3>{esc(t["name"])}</h3>'
            f'<p>{esc(t["body"])}</p>{topics_block}</div>'
        )
    detail = c.get("details")
    detail_block = ""
    if detail:
        items = "".join(
            f"<li><b>{esc(k)}.</b> {v}</li>" for k, v in detail.get("items", [])
        )
        detail_block = f"""<details class="guideline">
  <summary>{esc(detail["summary"])}</summary>
  <div class="inner">
    <p>{esc(detail.get("intro", ""))}</p>
    <ol>{items}</ol>
  </div>
</details>"""
    return f"""<section class="sec" id="cfp">
  <p class="eyebrow">Call for papers</p>
  <h2>Submission</h2>
  {intro}
  {dates_block}
  {"".join(types)}
  {detail_block}
</section>"""


def sec_notes(ev):
    notes = ev.get("notes") or []
    sponsors = ev.get("sponsors") or []
    if not notes and not sponsors:
        return ""
    inner = ""
    if notes:
        inner += '<div class="notes">' + "".join(f"<p>{n}</p>" for n in notes) + "</div>"
    if sponsors:
        lis = "".join(f"<li>{esc(s)}</li>" for s in sponsors)
        label = "<h3>Sponsors</h3>" if notes else ""
        inner += f'{label}<ul class="sponsors">{lis}</ul>'
    title = "Notes" if notes else "Sponsors"
    return f"""<section class="sec" id="notes">
  <p class="eyebrow">Acknowledgements</p>
  <h2>{title}</h2>
  {inner}
</section>"""


# ---------------------------------------------------------------- sidebar

def rail(ev, is_current, toc, prefix):
    facts = [("Date", ev["date"])]
    if ev.get("time"):
        facts.append(("Time", ev["time"]))
    if ev.get("room"):
        facts.append(("Room", ev["room"]))
    facts.append(("Venue", ev["venue"]))
    if ev.get("location"):
        facts.append(("Location", ev["location"]))
    fact_html = "".join(
        f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts
    )

    cards = [
        f"""<div class="card">
  <h4>At a glance</h4>
  <dl class="facts">{fact_html}</dl>
</div>"""
    ]

    if toc:
        links = "".join(f'<li><a href="#{i}">{esc(l)}</a></li>' for i, l in toc)
        cards.append(
            f'<div class="card"><h4>On this page</h4>'
            f'<ul class="toc">{links}</ul>'
            f'<a class="toc-more" href="{prefix}archive.html">All editions &rarr;</a></div>'
        )

    conj_name = {"VIS": "IEEE VIS", "VSS": "VSS", "OPAM": "OPAM"}[ev["series"]]
    conj_url = {"VIS": SITE["vis_url"], "VSS": SITE["vss_url"],
                "OPAM": "https://opam.net/"}[ev["series"]]
    conj_sub = ev["location"] if ev["location"] != "Virtual" else "Virtual meeting"
    cards.append(
        f"""<div class="card">
  <h4>In conjunction with</h4>
  <a class="conjunction" href="{conj_url}">
    <span class="badge">{SERIES_BADGE[ev["series"]]}<br>{ev["year"]}</span>
    <span><strong>{conj_name} {ev["year"]}</strong>{esc(conj_sub)}</span>
  </a>
</div>"""
    )

    return '<aside class="rail">\n' + "\n".join(cards) + "\n</aside>\n"


def pager(ev, prefix="../"):
    idx = YEAR_ORDER.index(ev)
    prev_ev = YEAR_ORDER[idx - 1] if idx > 0 else None
    next_ev = YEAR_ORDER[idx + 1] if idx < len(YEAR_ORDER) - 1 else None

    def cell(e, direction):
        if not e:
            return '<div class="empty"></div>'
        label = "Previous edition" if direction == "prev" else "Next edition"
        cls = "prev" if direction == "prev" else "next"
        return (
            f'<a class="{cls}" href="{page_url(e, prefix)}">'
            f'<span class="dir">{label}</span>'
            f'<span class="nm">{e["year"]} · {SERIES_NAME[e["series"]]}</span></a>'
        )

    return f"""<nav class="pager" aria-label="Other editions">
  {cell(prev_ev, "prev")}
  {cell(next_ev, "next")}
</nav>"""


# ------------------------------------------------------------------ pages

def build_event(ev, is_current, filename, prefix):
    toc = [("about", "Overview")]
    if ev.get("organizers"):
        toc.append(("organizers", "Organizers"))
    for g in ev.get("people", []):
        toc.append((slugify(g["heading"]), g["heading"]))
    if ev.get("talks"):
        groups = ev["talks"]
        toc.append(("program", "Papers and lightning talks" if len(groups) > 1
                    else groups[0]["heading"]))
    if ev.get("schedule"):
        toc.append(("schedule", "Schedule"))
    if ev.get("panel"):
        toc.append((slugify(ev["panel"]["heading"]), ev["panel"]["heading"]))
    if ev.get("cfp"):
        toc.append(("cfp", "Call for papers"))
    if ev.get("notes") or ev.get("sponsors"):
        toc.append(("notes", "Notes"))

    parts = [sec_about(ev, is_current, prefix)]

    if ev.get("organizers"):
        parts.append(
            f"""<section class="sec" id="organizers">
  <p class="eyebrow">Organizers</p>
  <h2>Who runs the workshop</h2>
  {mini_grid(ORGANIZERS)}
  <h3>Advisory board</h3>
  {mini_grid(ADVISORS)}
  <p class="sec-more"><a href="{prefix}about.html">Past organizers and affiliated groups &rarr;</a></p>
</section>"""
        )

    for g in ev.get("people", []):
        feature = is_current and g["heading"].lower().startswith("keynote")
        parts.append(sec_people(g, slugify(g["heading"]), feature=feature))

    if ev.get("talks"):
        parts.append(sec_program(ev))

    if ev.get("schedule"):
        parts.append(sec_schedule(ev))

    if ev.get("panel"):
        parts.append(sec_people(ev["panel"], slugify(ev["panel"]["heading"])))

    if ev.get("cfp"):
        parts.append(sec_cfp(ev))

    if ev.get("notes") or ev.get("sponsors"):
        parts.append(sec_notes(ev))

    parts.append(pager(ev, prefix) if not is_current else
                 f'<nav class="pager single" aria-label="Archive">'
                 f'<a class="next" href="{prefix}archive.html">'
                 f'<span class="dir">Archive</span>'
                 f'<span class="nm">Every VisXVision edition since 2017 &rarr;</span></a></nav>')

    title = ("VisXVision — " + ev["label"]) if is_current else (ev["label"] + " — VisXVision")
    if is_current:
        title = "VisXVision at IEEE VIS 2026"

    ld = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Event",
 "name":"{ev["name"].replace('"', "'")}",
 "startDate":"{ev["date_iso"]}",
 "eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
 "location":{{"@type":"Place","name":"{ev["venue"].replace('"', "'")}","address":"{ev["location"]}"}},
 "description":"{ev["theme"].replace('"', "'")}",
 "url":"https://{SITE['domain']}/{'' if is_current else 'events/'}{filename}"}}
</script>
"""

    canonical = f"https://{SITE['domain']}/{'' if is_current else 'events/'}{filename}"
    body = "".join(parts)
    return (
        head(title, ev["theme"], prefix, canonical, ld)
        + nav(prefix, "home" if is_current else "")
        + hero(ev, is_current)
        + f"""<div class="wrap layout">
  <main class="main" id="main">
{body}
  </main>
{rail(ev, is_current, toc, prefix)}
</div>
"""
        + footer(prefix)
    )


def build_archive():
    items = []
    for ev in reversed(YEAR_ORDER):
        is_current = ev["slug"] == CURRENT_SLUG
        now = '<span class="tl-now">Current</span>' if is_current else ""
        meta = [ev["date"], ev["venue"]]
        if ev["location"] and ev["location"] != "Virtual":
            meta.append(ev["location"])
        meta_html = "".join(f"<span>{esc(m)}</span>" for m in meta)
        items.append(
            f"""<li class="tl-item">
  <div class="tl-year">{ev["year"]}<span class="badge b-{ev["series"].lower()}">{SERIES_BADGE[ev["series"]]}</span></div>
  <div class="tl-body">
    <h3><a href="{page_url(ev, "")}">{esc(ev["name"])}</a>{now}</h3>
    <div class="meta">{meta_html}</div>
    <p>{ev["theme"]}</p>
  </div>
</li>"""
        )

    title = "Archive — VisXVision"
    desc = "Every VisXVision event since 2017, with speakers, programs, and schedules."
    return (
        head(title, desc, "", f"https://{SITE['domain']}/archive.html")
        + nav("", "archive")
        + f"""<div class="wrap" id="main">
  <div class="archive-head">
    <p class="eyebrow">Archive</p>
    <h1>Every edition since 2017</h1>
    <p>Twelve events across IEEE VIS, the Vision Sciences Society annual meeting, and
       OPAM. Each one has its own page with speakers, programs, and schedules where
       they were recorded.</p>
  </div>
  <ol class="timeline">
    {"".join(items)}
  </ol>
  <div style="height:64px"></div>
</div>
"""
        + footer("")
    )



def build_about():
    mission = "".join(f"<p>{p}</p>" for p in ABOUT_SERIES)
    goals = "".join(
        f"<li><b>{esc(t)}</b><span>{esc(d)}</span></li>" for t, d in ABOUT_GOALS
    )
    history = "".join(
        f"""<li class="hist-item">
  <div class="hist-year">{y}</div>
  <div class="hist-body"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>
</li>"""
        for y, t, d in HISTORY
    )
    rows = []
    for ev in reversed(YEAR_ORDER):
        rows.append(
            f"""<tr>
  <td class="y">{ev["year"]}</td>
  <td><a href="{page_url(ev, "")}">{esc(ev["label"])}</a></td>
  <td class="dim">{esc(ev["location"])}</td>
</tr>"""
        )
    editions = f"""<div class="table-wrap">
  <table class="editions">
    <thead><tr><th scope="col">Year</th><th scope="col">Event</th>
      <th scope="col">Location</th></tr></thead>
    <tbody>{"".join(rows)}</tbody>
  </table>
</div>"""

    past = "".join(
        f'<li><a href="{p["url"]}">{esc(p["name"])}</a> '
        f'<span class="dim">{esc(p["affil"])}</span></li>'
        for p in PAST_ORGANIZERS
    )
    aff = "".join(f'<li><a href="{p["url"]}">{esc(p["name"])}</a></li>' for p in AFFILIATED)
    past_aff = "".join(
        f'<li><a href="{p["url"]}">{esc(p["name"])}</a></li>' for p in PAST_AFFILIATED
    )

    title = "About — VisXVision"
    desc = ("VisXVision is a workshop series on the intersection of vision science and "
            "data visualization. Its history, goals, organizers, and affiliated groups.")
    return (
        head(title, desc, "", f"https://{SITE['domain']}/about.html")
        + nav("", "about")
        + f"""<div class="wrap narrow" id="main">
  <div class="page-head">
    <p class="eyebrow">About the series</p>
    <h1>Vision science and visualization, in the same room</h1>
    <p class="standfirst">VisXVision is a workshop series for researchers who study how
       people read data — from either side of the disciplinary line. It has run with
       IEEE VIS, the Vision Sciences Society, and OPAM since 2017.</p>
  </div>

  <div class="prose">
    {mission}

    <section class="sec">
      <p class="eyebrow">Goals</p>
      <h2>What we are trying to do</h2>
      <ul class="goals">{goals}</ul>
    </section>

    <section class="sec">
      <p class="eyebrow">History</p>
      <h2>How the series grew</h2>
      <ol class="hist">{history}</ol>
    </section>

    <section class="sec">
      <p class="eyebrow">Editions</p>
      <h2>Every event, in order</h2>
      {editions}
    </section>

    <section class="sec">
      <p class="eyebrow">Organizers</p>
      <h2>Organizing committee</h2>
      {mini_grid(ORGANIZERS)}
      <h3>Advisory board</h3>
      {mini_grid(ADVISORS)}
    </section>

    <section class="sec">
      <p class="eyebrow">Past organizers</p>
      <h2>People who built the earlier editions</h2>
      <p class="sub">Affiliations are as of the time each person organized an edition.</p>
      <ul class="plain-list">{past}</ul>
    </section>

    <section class="sec">
      <p class="eyebrow">Community</p>
      <h2>Affiliated groups</h2>
      <ul class="plain-list cols">{aff}</ul>
      <h3>Past affiliations</h3>
      <ul class="plain-list cols dim-list">{past_aff}</ul>
    </section>
  </div>
</div>
"""
        + footer("")
    )


def build_research():
    def paper_list(papers):
        return "".join(
            f'<li><a href="{html.escape(url, quote=True)}">{esc(title)}</a></li>'
            for title, url in papers
        )

    proceedings = "".join(
        f"""<li>
  <a href="{html.escape(paper["url"], quote=True)}">{esc(paper["title"])}</a>
  <span class="dim">({esc(paper["kind"])})</span>
  <br><span class="dim">{esc(paper["authors"])}</span>
</li>"""
        for paper in RESEARCH_PROCEEDINGS
    )
    past = "".join(
        f"""<ul class="plain-list">{paper_list(papers)}</ul>"""
        for heading, papers in RESEARCH_PAST
    )

    title = "Research — VisXVision"
    desc = ("Workshop papers and selected publications at the intersection of "
            "vision science and data visualization.")
    return (
        head(title, desc, "", f"https://{SITE['domain']}/research.html")
        + nav("", "research")
        + f"""<div class="wrap narrow" id="main">
  <div class="page-head">
    <p class="eyebrow">Research</p>
    <h1>Research at the intersection of vision science and visualization</h1>
    <p class="standfirst">A collection of workshop papers and peer-reviewed work
       showing how visualization and vision science advance each other.</p>
  </div>

  <div class="prose">
    <section class="papersec">
      <p class="eyebrow">Workshop papers &amp; proceedings</p>
      <h2>VisXVision@VIS 2026</h2>
      <p>Starting at IEEE VIS 2026, accepted papers of VisXVision@VIS are included
         in the IEEE Digital Library proceedings, with DOIs assigned to individual
         papers. Author-specified non-archival papers are not included.</p>
      <ul class="plain-list">{proceedings}</ul>
    </section>

    <section class="papersec">
      <p class="eyebrow">Relevant publications</p>
      <h2>Recent work (2025–present)</h2>
      <ul class="plain-list">{paper_list(RESEARCH_RECENT)}</ul>
    </section>

    <section class="papersec">
      <h2>Even more…</h2>
      <p>Find more VisXVision papers at
         <a href="{html.escape(RESEARCH_MORE_URL, quote=True)}">VisPerception.com</a>,
         curated by James Scott-Brown.</p>
      <p>If you have a relevant publication you’d like to be featured, email
         <a href="mailto:{html.escape(RESEARCH_CONTACT, quote=True)}">{esc(RESEARCH_CONTACT)}</a>.</p>
    </section>
  </div>
</div>
"""
        + footer("")
    )


def _ics_escape(text):
    return (text.replace("\\", "\\\\").replace(";", "\\;")
                .replace(",", "\\,").replace("\n", "\\n"))


def _ics_fold(line):
    """RFC 5545 wants lines folded at 75 octets."""
    out, buf, size = [], "", 0
    for ch in line:
        n = len(ch.encode("utf-8"))
        if size + n > 74:
            out.append(buf)
            buf, size = " " + ch, 1 + n
        else:
            buf += ch
            size += n
    out.append(buf)
    return "\r\n".join(out)


def make_ics(ev):
    """A calendar file for the current edition."""
    if not (ev.get("ics_start") and ev.get("ics_end")):
        return
    desc = (ev["theme"] + " Program and call for papers: "
            f"https://{SITE['domain']}/")
    place = ", ".join(x for x in (ev.get("room"), ev["location"]) if x)
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//VisXVision//Workshop series//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        f"UID:{ev['slug']}@visxvision.com",
        "DTSTAMP:20260101T000000Z",
        f"DTSTART:{ev['ics_start']}",
        f"DTEND:{ev['ics_end']}",
        "SUMMARY:" + _ics_escape(f"VisXVision — {ev['label']}"),
        "LOCATION:" + _ics_escape(place),
        "DESCRIPTION:" + _ics_escape(desc),
        f"URL:https://{SITE['domain']}/",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    write(ev["ics"], "\r\n".join(_ics_fold(l) for l in lines) + "\r\n")


def build_sitemap():
    urls = [
        ("index.html", 1.0),
        ("archive.html", 0.8),
        ("about.html", 0.7),
        ("research.html", 0.7),
    ]
    for ev in reversed(YEAR_ORDER):
        if ev["slug"] != CURRENT_SLUG:
            urls.append((f'events/{ev["slug"]}.html', 0.6))
    entries = "".join(
        f"  <url><loc>https://{SITE['domain']}/{'' if p == 'index.html' else p}</loc>"
        f"<priority>{w}</priority></url>\n"
        for p, w in urls
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{entries}</urlset>\n")


def build_robots():
    return f"User-agent: *\nAllow: /\nSitemap: https://{SITE['domain']}/sitemap.xml\n"


def build_404():
    title = "Page not found — VisXVision"
    desc = "That page does not exist. Browse every VisXVision edition instead."
    return (
        head(title, desc, "", f"https://{SITE['domain']}/404.html")
        + nav("", "")
        + f"""<div class="wrap" id="main">
  <div class="archive-head">
    <p class="eyebrow">404</p>
    <h1>That page isn&rsquo;t here</h1>
    <p>The link may be from an older version of the site. Every edition since 2017
       is in the archive, and the current workshop is on the homepage.</p>
    <p style="margin-top:26px">
      <a href="index.html">Current edition</a> &nbsp;·&nbsp;
      <a href="archive.html">All editions</a>
    </p>
  </div>
  <div style="height:120px"></div>
</div>
"""
        + footer("")
    )


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("  wrote", path, f"({len(text):,} bytes)")


def make_dotfield():
    """A scatter of dots, tiled behind the hero. Deterministic."""
    rnd = random.Random(7)
    size = 280
    dots = []
    for _ in range(58):
        x = round(rnd.uniform(0, size), 1)
        y = round(rnd.uniform(0, size), 1)
        r = round(rnd.choice([0.7, 0.9, 1.1, 1.3, 1.6, 2.0, 2.5]), 1)
        o = round(rnd.uniform(0.10, 0.42), 2)
        dots.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill-opacity="{o}"/>')
    for _ in range(7):
        x = round(rnd.uniform(0, size), 1)
        y = round(rnd.uniform(0, size), 1)
        r = round(rnd.uniform(4, 9), 1)
        dots.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke-opacity="0.16" '
            f'stroke-width="1"/>'
        )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" fill="#ffffff" stroke="#ffffff">'
        + "".join(dots)
        + "</svg>"
    )
    write("assets/img/dotfield.svg", svg)


def main():
    print("Building VisXVision site…")
    make_dotfield()

    write("index.html", build_event(CURRENT, True, "index.html", ""))
    for ev in EVENTS:
        if ev["slug"] == CURRENT_SLUG:
            continue
        write(
            f"events/{ev['slug']}.html",
            build_event(ev, False, f"{ev['slug']}.html", "../"),
        )
    write("archive.html", build_archive())
    write("about.html", build_about())
    write("research.html", build_research())
    write("404.html", build_404())
    write("sitemap.xml", build_sitemap())
    write("robots.txt", build_robots())
    make_ics(CURRENT)
    print("Done.")


if __name__ == "__main__":
    main()
