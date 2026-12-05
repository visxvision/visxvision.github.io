# VisXVision — workshop website

Static site for the VisXVision workshop series (vision science × data visualization): **https://visxvision.github.io/**

Old WordPress site: **https://visxvision.com/**

## Structure

```
index.html            the current edition (updated till IEEE VIS 2026)
about.html            the series history
archive.html          every edition since 2017
research.html         workshop papers and relevant publications
events/*.html         one page per past edition
visxvision-2026.ics   calendar file for the current edition
sitemap.xml           generated
robots.txt            generated
assets/css/style.css  all styling
assets/img/           img src
content.py            all info about speakers, programs, schedules, etc.
build.py              website generator
```

## Editing

To edit and update, please use `content.py`:

- `SITE` — title, domain, external links
- `CURRENT_SLUG` — which edition appears on the homepage
- `ABOUT_SERIES`, `ABOUT_GOALS` — the series copy, used on the homepage and about page
- `HISTORY` — the year-by-year milestones on the about page
- `RESEARCH_PROCEEDINGS`, `RESEARCH_RECENT`, `RESEARCH_PAST` — workshop papers and publications
- `ORGANIZERS`, `ADVISORS`, `PAST_ORGANIZERS`, `AFFILIATED`, `PAST_AFFILIATED`
- `EVENTS` — one dict per edition, in chronological order

Each event dict accepts these keys (all optional except the first few):

| key | meaning |
| --- | --- |
| `slug`, `year`, `series` (`VIS`/`VSS`/`OPAM`), `label`, `name`, `theme` | identity |
| `date`, `date_iso`, `time`, `venue`, `location`, `room` | logistics |
| `edition` | the pill shown in the hero, e.g. `4th VIS workshop` |
| `status` | `current` or `past` |
| `ics`, `ics_start`, `ics_end` | calendar file for the current edition (UTC) |
| `about` | list of paragraphs |
| `people` | list of `{heading, sub, eyebrow, compact, items}` groups |
| `panel` | same shape, rendered after the schedule |
| `talks` | list of `{heading, sub, note, items}` groups |
| `schedule` | `{heading, caption, rows: [{time, what, kind}]}` |
| `cfp` | `{intro, dates, types, details}` |
| `sponsors`, `notes` | closing material |
| `organizers` | `True` to render the shared organizer and advisory lists |

`kind` on a schedule row may be `keynote`, `talk`, `panel`, `break`, or `admin`;
it only controls the row's styling.

## Build

```bash
python3 build.py
```

Regenerating is idempotent — it rewrites the HTML in place. Output is plain HTML,
so GitHub Pages can serve the directory as-is.

## Publishing to GitHub Pages

1. Push this directory to the repository `visxvision/visxvision.github.io`.
2. Settings → Pages → Source: *Deploy from a branch* → `main` / `/ (root)`.
3. For the custom domain, the `CNAME` file already contains `visxvision.com`.
   Remember to point the domain's DNS at GitHub Pages (available in WordPress account).

## Adding the next edition

1. Add a new dict to `EVENTS` in `content.py`.
2. Set `CURRENT_SLUG` to its slug.
3. Set the previous current edition's `status` to `past` and drop its `cfp` key if
   the deadline has gone.
4. `python3 build.py`.

The archive page, the about page, the footer, the "on this page" rail, the sitemap,
and the prev/next pager all derive from `EVENTS`, so nothing else needs touching.
