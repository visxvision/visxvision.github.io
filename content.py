# -*- coding: utf-8 -*-
"""
Content for the VisXVision website.

Everything the site says lives here. To add a new edition, append an entry to
EVENTS and flip CURRENT_SLUG; then re-run `python3 build.py`.
"""

SITE = {
    "title": "VisXVision",
    "tagline": "Vision science × data visualization",
    "domain": "visxvision.github.io",
    "description": (
        "VisXVision is a workshop series on the intersection of vision science "
        "and data visualization, held with IEEE VIS, the Vision Sciences Society "
        "(VSS), and OPAM."
    ),
    "research_url": "https://visxvision.github.io/research.html",
    "twitter": "https://twitter.com/visxvision",
    "vis_url": "https://ieeevis.org/",
    "vss_url": "https://www.visionsciences.org/",
}

CURRENT_SLUG = "2026-vis"

# Shared copy used on the current-edition page.
ABOUT_SERIES = [
    "VisXVision brings together two communities that study the same thing from "
    "opposite directions. Vision scientists ask how the human visual system "
    "extracts information from a display; visualization researchers design those "
    "displays and need to know what people actually see, remember, and decide. "
    "The gap between those two questions is where this workshop lives.",

    "The series started in May 2017 as an informal satellite meeting at the Vision "
    "Sciences Society, organized by a small group of researchers who kept citing "
    "each other. It grew into a peer-reviewed workshop at IEEE VIS in 2019 in "
    "Vancouver, and has run at VIS since: virtually in 2021, in "
    "Melbourne in 2023, and in Boston in 2026. Between the VIS workshops we have "
    "hosted satellite events at VSS in 2018, 2024, and 2026, and meetups at "
    "VIS 2017, VIS 2018, and OPAM 2017.",
]

ABOUT_GOALS = [
    ("Give visualization theory an empirical floor.",
     "Claims about encodings, aesthetics, and chart design are claims about human "
     "perception and cognition. We want those claims tested with the methods that "
     "vision science already has, rather than settled by convention."),
    ("Give vision science real problems.",
     "Charts are a strange and useful stimulus class: dense, semantic, and made by "
     "people who care about a specific decision. They raise questions about "
     "ensemble coding, attention, color, and memory that lab stimuli rarely do."),
    ("Make findings hold up.",
     "Since 2026 the workshop has explicitly invited replication papers. A "
     "carefully executed failure to replicate is a contribution, and we review it "
     "on the transparency of the process rather than the p-value of the outcome."),
    ("Build the next generation of the field.",
     "Every edition is deliberately structured to put students and newcomers in "
     "the same room as established researchers from both communities, through "
     "lightning talks, poster sessions, and long breaks."),
]

ORGANIZERS = [
    {"name": "Arran Zeyu Wang", "affil": "UNC Chapel Hill", "url": "https://arranzeyuwang.github.io/"},
    {"name": "Sheng Long", "affil": "Northwestern University", "url": "https://mika-long.github.io/"},
    {"name": "Ghulam Jilani Quadri", "affil": "University of Oklahoma", "url": "http://jiquadcs.com"},
    {"name": "Clementine Zimnicki", "affil": "UW–Madison", "url": "http://clementinezimnick.github.io"},
    {"name": "Ouxun Jiang", "affil": "Northwestern University", "url": "https://twitter.com/OuxunJiang"},
]

ADVISORS = [
    {"name": "Danielle Albers Szafir", "affil": "UNC Chapel Hill", "url": "https://danielleszafir.com/"},
    {"name": "Cindy Xiong Bearfield", "affil": "Georgia Tech", "url": "https://cyxiong.com/"},
    {"name": "Matthew Kay", "affil": "Northwestern University", "url": "https://www.mjskay.com/"},
]

# Affiliations are as of the time each person organized an edition.
PAST_ORGANIZERS = [
    {"name": "Madison Elliott", "affil": "University of British Columbia", "url": "https://maelliott1010.github.io/"},
    {"name": "Christie Nothelfer", "affil": "Nielsen Inc.", "url": "https://www.cnothelfer.com"},
    {"name": "Zoya Bylinskii", "affil": "Adobe Research", "url": "http://zoyathinks.com/"},
    {"name": "Steve Haroz", "affil": "Université Paris-Saclay, Inria", "url": "http://steveharoz.com"},
    {"name": "Racquel Fygenson", "affil": "Northeastern University", "url": "http://racquelfygenson.com"},
    {"name": "Madeline Awad", "affil": "Northwestern University", "url": "https://twitter.com/madelinefawad/"},
]

AFFILIATED = [
    {"name": "VisuaLab, UNC & CU Boulder", "url": "https://unc-visualab.org/"},
    {"name": "MU Collective, Northwestern", "url": "https://mucollective.northwestern.edu/"},
    {"name": "Georgia Tech Visualization Lab", "url": "https://vis.gatech.edu/"},
    {"name": "DIV Lab, University of Oklahoma", "url": "https://www.div-lab.org/"},
    {"name": "Visual Reasoning Lab, UW–Madison", "url": "https://schlosslab.discovery.wisc.edu/"},
    {"name": "Visual Thinking Lab, Northwestern", "url": "http://viscog.psych.northwestern.edu"},
]

PAST_AFFILIATED = [
    {"name": "UBC Visual Cognition Lab", "url": "http://viscoglab.psych.ubc.ca"},
    {"name": "MIT CSAIL", "url": "https://www.csail.mit.edu"},
    {"name": "Harvard Visual Computing Group", "url": "http://vcg.seas.harvard.edu"},
    {"name": "Khoury Data Visualization Lab, Northeastern", "url": "https://vis.khoury.northeastern.edu/"},
]

# Series-level milestones, shown on the about page.
HISTORY = [
    ("2017", "A satellite meeting",
     "The series began at VSS in St. Pete Beach as a room of vision scientists "
     "curious about information visualization. Later that year came the first VIS "
     "meetup in Phoenix and a panel at OPAM in Vancouver."),
    ("2018", "A longer format",
     "A full afternoon satellite event at VSS with seven short talks and a panel, "
     "plus a second lightning-talk meetup at VIS in Berlin."),
    ("2019", "The first peer-reviewed workshop",
     "VisXVision became an official IEEE VIS workshop in Vancouver, with short "
     "papers, posters, and three invited speakers. Accepted papers were archived "
     "in the IEEE digital library."),
    ("2020", "A year without a room",
     "With the conference calendar collapsed into a screen, the series published a "
     "guide to visualization-relevant content at the virtual VSS meeting instead."),
    ("2021", "Biennial, and hybrid",
     "The second VIS workshop ran online with three keynotes, a paper track, and "
     "breakout-room workshopping. It established the every-other-year rhythm at VIS."),
    ("2023", "Melbourne",
     "Three invited speakers, short paper and lightning talks, and a memorial "
     "session for Steve Palmer."),
    ("2024", "Back at VSS",
     "An evening satellite event with two invited speakers and a community poster "
     "session."),
    ("2026", "Two editions in one year",
     "A satellite event at VSS in May with two keynotes and five lightning talks, "
     "then a return to IEEE VIS in Boston in November with a keynote, paper "
     "sessions, and a panel — and, for the first time, a dedicated replication track."),
]


EVENTS = [
    # ------------------------------------------------------------------ 2017 VSS
    {
        "slug": "2017-vss",
        "year": 2017,
        "series": "VSS",
        "label": "VSS 2017 satellite meeting",
        "name": "Visualization Meets Vision Science",
        "theme": "The first VisXVision event: a satellite meeting for vision scientists curious about information visualization.",
        "date": "May 23, 2017",
        "date_iso": "2017-05-23",
        "location": "St. Pete Beach, Florida",
        "venue": "Vision Sciences Society Annual Meeting",
        "edition": "Inaugural event",
        "status": "past",
        "about": [
            "We hosted our first event on May 23, 2017: a satellite meeting for vision science researchers to learn about and discuss the "
            "field of information visualization.",
            "The meeting began with a presentation on what InfoVis research is like "
            "and why cognitive psychologists might care about it. Research talks "
            "followed from five researchers already working at the intersection of "
            "visualization and vision science. It closed with a round-table "
            "introduction, open discussion, and an exchange of contacts and ideas.",
        ],
        "talks": [{
            "heading": "Talks",
            "note": "Opening presentation on information visualization research, then five research talks.",
            "items": [
                {"title": "Changing task demands limits feature based attention",
                 "authors": "Madison Elliott & Ron Rensink", "affil": "University of British Columbia"},
                {"title": "Curse of knowledge in visual data communication",
                 "authors": "Cindy Xiong & Steve Franconeri", "affil": "Northwestern University"},
                {"title": "Rapid feature-selection benefits from feature redundancy",
                 "authors": "Christie Nothelfer & Steve Franconeri", "affil": "Northwestern University"},
                {"title": "Designing for data and vision: ensembles, constancy, and color models",
                 "authors": "Danielle Albers Szafir", "affil": "University of Colorado Boulder"},
                {"title": "How studying the perception of visualizations is like studying the perception of scenes",
                 "authors": "Zoya Bylinskii & Aude Oliva", "affil": "Massachusetts Institute of Technology"},
            ],
        }],
        "notes": [
            "The format was deliberately loose. The point was less to present finished "
            "work than to find out whether anyone else in the room cared about the same "
            "questions. They did.",
        ],
    },

    # ------------------------------------------------------------------ 2017 VIS
    {
        "slug": "2017-vis",
        "year": 2017,
        "series": "VIS",
        "label": "IEEE VIS 2017 meetup",
        "name": "Vision Science at InfoVis",
        "theme": "A meetup of lightning talks on work in progress, plus a panel on what the two fields owe each other.",
        "date": "October 2017",
        "date_iso": "2017-10-01",
        "location": "Phoenix, Arizona",
        "venue": "IEEE VIS 2017",
        "edition": "First VIS meetup",
        "status": "past",
        "about": [
            "Our first appearance at IEEE VIS was a meetup rather than a workshop. "
            "Presenters gave lightning talks about their latest work at the "
            "intersection of vision science and visualization, most of it unpublished "
            "and given in order to get feedback rather than to report results.",
            "The meetup closed with a panel, <em>Vision Science Meets Visualization</em>, "
            "bringing together four researchers whose work had already crossed the "
            "boundary in both directions.",
        ],
        "talks": [{
            "heading": "Lightning talks",
            "items": [
                {"title": "Correlation Judgment", "authors": "Fumeng Yang"},
                {"title": "Open vs Closed Shapes", "authors": "David Burlinson"},
                {"title": "Color Design for Tableau 10", "authors": "Maureen Stone"},
                {"title": "From Spatial Frequencies to ISOTYPE", "authors": "Steve Haroz"},
                {"title": "Uncertainty in Visualizations", "authors": "Alex Kale"},
                {"title": "BubbleView", "authors": "Nam Wook Kim"},
                {"title": "Predicting Attention for Design Feedback", "authors": "Zoya Bylinskii"},
                {"title": "How Do We Read Line Charts?", "authors": "Christie Nothelfer"},
                {"title": "Task Demands Affect Feature Selection", "authors": "Madison Elliott"},
            ],
        }],
        "people": [{
            "heading": "Panel",
            "sub": "Vision Science Meets Visualization",
            "items": [
                {"name": "Ruth Rosenholtz", "affil": "MIT",
                 "talk_title": "Peripheral Vision and Usability",
                 "bio": ["Principal Research Scientist in MIT's Department of Brain and "
                         "Cognitive Sciences and a member of CSAIL. Her lab studies visual "
                         "search, perceptual organization, visual clutter, and peripheral "
                         "vision, and builds predictive computational models of visual "
                         "processing that are applied to the design of interfaces and "
                         "information visualizations."]},
                {"name": "Ronald Rensink", "affil": "University of British Columbia",
                 "talk_title": "Visualization and Vision Science",
                 "bio": ["Associate Professor in the departments of Computer Science and "
                         "Psychology at UBC, and part of the UBC Cognitive Systems Program. "
                         "His research covers visual perception, especially visual attention, "
                         "information visualization, and visual analytics."]},
                {"name": "Steven Franconeri", "affil": "Northwestern University",
                 "bio": ["Professor of Psychology at Northwestern University and Director "
                         "of the Northwestern Cognitive Science Program. His lab studies "
                         "visual thinking, graph comprehension, and data visualization."]},
                {"name": "Karen Schloss", "affil": "University of Wisconsin–Madison",
                 "talk_title": "A Color Inference Approach to Interpreting Colors in Information Visualization",
                 "bio": ["Assistant Professor in the Department of Psychology and the "
                         "Wisconsin Institute for Discovery. Her Visual Perception and "
                         "Cognition Lab studies color cognition, information visualization, "
                         "perceptual organization, and navigation in virtual environments."]},
            ],
        }],
    },

    # ----------------------------------------------------------------- 2017 OPAM
    {
        "slug": "2017-opam",
        "year": 2017,
        "series": "OPAM",
        "label": "OPAM 2017 panel",
        "name": "Discover Pasteur's Quadrant",
        "theme": "An interdisciplinary panel at the Object Perception, Attention, and Memory meeting, on the research communities that border our own.",
        "date": "November 2017",
        "date_iso": "2017-11-10",
        "location": "Vancouver, BC",
        "venue": "Object Perception, Attention, and Memory (OPAM) 2017",
        "edition": "Panel",
        "status": "past",
        "about": [
            "Steve Franconeri hosted an interdisciplinary panel at OPAM 2017, "
            "<em>Discover Pasteur's Quadrant: Four research communities that will "
            "inspire your work</em>, making the case that the most interesting problems "
            "sit in use-inspired basic research rather than at either pure end of the "
            "spectrum.",
            "Tamara Munzner's contribution, <em>Data Visualization as a Driver for "
            "Visual Cognition Research</em>, argued that visualization is not merely an "
            "application area for vision science but a source of questions that the "
            "field would not otherwise have asked.",
        ],
        "people": [{
            "heading": "Panelists",
            "items": [
                {"name": "Steve Franconeri", "affil": "Northwestern University", "role": "Organizer"},
                {"name": "Tamara Munzner", "affil": "University of British Columbia",
                 "talk_title": "Data Visualization as a Driver for Visual Cognition Research"},
            ],
        }],
        "notes": [
            "Jeremy Wolfe, the OPAM keynoter, remarked that Munzner's talk opened "
            "millennia-worth of dissertation material for vision scientists — which is "
            "roughly the argument the VisXVision series has been making ever since.",
        ],
    },

    # ------------------------------------------------------------------ 2018 VSS
    {
        "slug": "2018-vss",
        "year": 2018,
        "series": "VSS",
        "label": "VSS 2018 satellite event",
        "name": "Visualization Meets Vision Science",
        "theme": "A full afternoon satellite event with seven short talks, a panel, and a guest speaker.",
        "date": "May 2018",
        "date_iso": "2018-05-20",
        "location": "St. Pete Beach, Florida",
        "venue": "Vision Sciences Society Annual Meeting",
        "edition": "Satellite event",
        "status": "past",
        "about": [
            "Following the 2017 meeting, we ran a longer satellite event at VSS 2018: "
            "seven short talks from researchers at the boundary between the fields, a "
            "panel Q&amp;A with all presenters, a guest talk, and an introduction to the "
            "upcoming Journal of Vision special issue on visualization.",
            "The session closed with a meet-and-greet with refreshments, which is where "
            "most of the actual collaboration happened.",
        ],
        "schedule": {
            "heading": "Talk schedule",
            "caption": "VSS 2018 satellite event, Visualization Meets Vision Science",
            "rows": [
                {"time": "2:00", "what": "Introduction", "kind": "admin"},
                {"time": "2:05", "what": "<em>Open vs Closed Perceptual Categories Persist in the Context of Overplotting and with Real-World Data</em> — David Burlinson", "kind": "talk"},
                {"time": "2:17", "what": "<em>Perceptual averaging in visual communication: Ensemble representations in the perception of scientific data in graphs</em> — Stefan Uddenberg", "kind": "talk"},
                {"time": "2:23", "what": "<em>Data Visualization in Introductory Psychology Textbooks</em> — Jeremy Wilmer", "kind": "talk"},
                {"time": "2:29", "what": "<em>Using Analogies to Teach Novel Graphics</em> — Emily Laitin", "kind": "talk"},
                {"time": "2:35", "what": "<em>Missing the forest and the trees in animated charts</em> — Nicole Jardine", "kind": "talk"},
                {"time": "2:41", "what": "<em>Exploring Attention on Large-scale Visualizations using ZoomMaps, a Zoomable Crowdsourced Interface</em> — Anelise Newman", "kind": "talk"},
                {"time": "2:47", "what": "<em>The role of spatial organization for interpreting colormap data visualizations</em> — Shannon Sibrel", "kind": "talk"},
                {"time": "2:53", "what": "All presenters on panel Q&amp;A", "kind": "panel"},
                {"time": "3:08", "what": "Guest speaker — Brian Fisher", "kind": "keynote"},
                {"time": "3:23", "what": "Journal of Vision special issue editor presentation and Q&amp;A", "kind": "admin"},
                {"time": "3:38", "what": "Meet &amp; Greet with refreshments", "kind": "break"},
            ],
        },
        "sponsors": ["Adobe Inc.", "Visual Thinking Lab, Northwestern University", "VisuaLab, University of Colorado Boulder"],
    },

    # ------------------------------------------------------------------ 2018 VIS
    {
        "slug": "2018-vis",
        "year": 2018,
        "series": "VIS",
        "label": "IEEE VIS 2018 meetup",
        "name": "Vision Science at VIS",
        "theme": "Nine lightning talks in Berlin, most of them on work still in progress.",
        "date": "October 2018",
        "date_iso": "2018-10-21",
        "location": "Berlin, Germany",
        "venue": "IEEE VIS 2018",
        "edition": "Meetup",
        "status": "past",
        "about": [
            "At VIS 2018 in Berlin we ran another meetup of lightning talks. Many "
            "presenters showed unpublished and ongoing work specifically to get "
            "critique, so no slides were archived from the session.",
            "The talks ranged from color map design at Tableau to crowding effects in "
            "word clouds, and included a set of results that later became part of the "
            "replication literature the workshop now solicits.",
        ],
        "talks": [{
            "heading": "Lightning talks",
            "note": "Slides are not available: many presenters gave talks on unpublished and ongoing work for critique and feedback.",
            "items": [
                {"title": "Rainbows Gone Good", "authors": "Maureen Stone", "affil": "Tableau Research"},
                {"title": "Distortion for Science: 3D Pie Charts to Settle the Arc vs. Area Question", "authors": "Robert Kosara", "affil": "Tableau Research"},
                {"title": "Modelling Cluster Multi-factor Perception in Scatterplots using Merge Trees", "authors": "Ghulam Jilani Quadri", "affil": "University of South Florida"},
                {"title": "Extreme Visual-Linguistic Interference in Recall of Graph Information", "authors": "Steve Haroz", "affil": "INRIA"},
                {"title": "Visual Features as Information Carriers", "authors": "Ron Rensink", "affil": "University of British Columbia"},
                {"title": "Benefits of Bayesian Hierarchical Models for Inferring Just-Noticeable Differences", "authors": "Alex Kale", "affil": "University of Washington"},
                {"title": "Exploring Crowding Effects on Font Size Encodings", "authors": "Eric Alexander", "affil": "Carleton College"},
                {"title": "The Interaction between Visual Encodings and Value on Perceptual Biases in Ratio Judgements", "authors": "Caitlyn McColeman", "affil": "Northwestern University"},
                {"title": "Understanding Complex Ensemble Perception with Multi-Class Scatterplots", "authors": "Madison Elliott", "affil": "University of British Columbia"},
            ],
        }],
    },

    # ------------------------------------------------------------------ 2019 VIS
    {
        "slug": "2019-vis",
        "year": 2019,
        "series": "VIS",
        "label": "IEEE VIS 2019 workshop",
        "name": "Novel Directions in Vision Science and Visualization Research",
        "theme": "The first official VisXVision workshop at IEEE VIS, with peer-reviewed short papers, posters, and three invited speakers.",
        "date": "October 2019",
        "date_iso": "2019-10-20",
        "location": "Vancouver, BC",
        "venue": "IEEE VIS 2019",
        "edition": "1st VIS workshop",
        "status": "past",
        "about": [
            "After two years of meetups, 2019 was the first official event with a "
            "review process: a workshop with poster presentations, short paper talks, "
            "and invited speakers, held at IEEE VIS in Vancouver.",
            "The specific goal was to provide a forum where vision science and "
            "visualization researchers could share cutting-edge work at the "
            "intersection in preparation for publishing and presenting it at IEEE VIS "
            "and in the Journal of Vision special issue on visualization.",
            "Peer-reviewed short papers were presented as talks, with a poster session "
            "alongside. Paper drafts are archived on IEEE Xplore.",
        ],
        "people": [{
            "heading": "Invited speakers",
            "items": [
                {"name": "Jeremy Wolfe", "affil": "Harvard Medical School",
                 "role": "Visual search",
                 "talk_title": "If you want people to find \u201cit\u201d, what should \u201cit\u201d look like?",
                 "bio": ["Decades of research on visual search have given us a good "
                         "understanding of how people look for targets among distractors. "
                         "Knowing how people search is not the same as knowing how to "
                         "design searchable stimuli, especially when users must search "
                         "those stimuli for a variety of different targets. This talk "
                         "explores what the rules governing the deployment of visual "
                         "attention suggest to the creators of new visualizations."]},
                {"name": "Timothy Brady", "affil": "UC San Diego",
                 "role": "Working memory",
                 "talk_title": "How much visual information we can hold in mind at once: the role of visual ensembles and semantic knowledge",
                 "bio": ["When processing complex displays, people need to hold "
                         "information actively in mind to compare or integrate it. Our "
                         "ability to do so is remarkably limited. This talk discusses what "
                         "aspects of visual information people can easily hold in mind, "
                         "what is extremely difficult, and how these limits relate to "
                         "visualization design."]},
                {"name": "Darko Odic", "affil": "University of British Columbia",
                 "role": "Visual magnitudes",
                 "talk_title": "How perception perceives number, time, and space",
                 "bio": ["The perception of visual magnitudes — length, area, time, "
                         "number — has been a foundational question since Weber and "
                         "Helmholtz. This talk covers how the perceptual system handles "
                         "competing magnitude dimensions, why surface area perception is "
                         "susceptible to systematic illusions, and how magnitude "
                         "representations support finding maxima and minima in a set."]},
            ],
        }],
        "sponsors": ["Adobe Inc.", "VisuaLab, University of Colorado Boulder", "Visual Thinking Lab, Northwestern University"],
    },

    # ------------------------------------------------------------------ 2020 VSS
    {
        "slug": "2020-vss",
        "year": 2020,
        "series": "VSS",
        "label": "V-VSS 2020 guide",
        "name": "VIS-Related Content at V-VSS 2020",
        "theme": "A curated guide to visualization-relevant talks at the virtual Vision Sciences Society meeting.",
        "date": "June 2020",
        "date_iso": "2020-06-01",
        "location": "Virtual",
        "venue": "Vision Sciences Society Annual Meeting (virtual)",
        "edition": "Community guide",
        "status": "past",
        "about": [
            "In 2020 the conference calendar collapsed into a screen, so instead of a "
            "satellite event we published a guide to the visualization-relevant "
            "content at V-VSS: five abstracts from researchers in the VisXVision "
            "community, collected in one place so that people arriving from the "
            "visualization side knew what to look for.",
        ],
        "talks": [{
            "heading": "Abstracts in the guide",
            "items": [
                {"title": "The Set Size Bias in Ensemble Comparison (Or Why Showing Raw Data May Be Misleading)",
                 "authors": "Steve Haroz",
                 "note": "Ensemble coding of position, length, and redundant combinations is far noisier than single-item comparison, and responses are biased toward the larger set — a problem for charts that do not have equal numbers of items per group."},
                {"title": "Toward a Science of Effect Size Perception: the Case of Introductory Psychology Textbooks",
                 "authors": "Sarah Kerns, Elisabeth Grinspoon, Laura Germine & Jeremy Wilmer",
                 "note": "A survey of 23 introductory textbooks found that graphs of means indicate the distribution of individual data points less than five percent of the time. A drawing-based measure then showed that readers inflate effect sizes substantially."},
                {"title": "Further Evidence that Probability Density Shape is a Proxy for Correlation",
                 "authors": "Madison Elliott & Ronald Rensink",
                 "note": "Correlation discrimination in two-class scatterplots is asymmetric and resists feature-based selection, supporting the proposal that perceived correlation is read from the width of the dot cloud's density function."},
                {"title": "Correlation structure does not affect number judgment",
                 "authors": "Ford Atwater, Madison Elliott, Caitlin Coyiuto & Ronald Rensink",
                 "note": "Number judgments were unaffected by the correlation structure of the target population, while correlation judgments were affected by dot count — evidence that the two estimates draw on separable information."},
                {"title": "Shape size judgments are influenced by fill and contour closure",
                 "authors": "David Burlinson & Danielle Szafir",
                 "note": "Open shapes must be drawn smaller to appear the same size as filled shapes, supporting the open-object illusion and arguing for symbol sets normalized for perceived size."},
            ],
        }],
    },

    # ------------------------------------------------------------------ 2021 VIS
    {
        "slug": "2021-vis",
        "year": 2021,
        "series": "VIS",
        "label": "IEEE VIS 2021 workshop",
        "name": "On Novel Directions in Vision Science and Visualization Research",
        "theme": "The second biennial workshop, held virtually, with three keynotes and a paper track.",
        "date": "October 25, 2021",
        "date_iso": "2021-10-25",
        "location": "Virtual",
        "venue": "IEEE VIS 2021",
        "edition": "2nd VIS workshop",
        "time": "8:00 – 11:30 CDT",
        "status": "past",
        "about": [
            "Interdisciplinary work across vision science and visualization has "
            "provided a new lens to advance research methods and the empirical "
            "understanding of how people see and make sense of visualized data. By "
            "studying how people leverage visual cognition to perceive and interpret "
            "data, researchers gain direct insight into how well visualizations "
            "achieve user goals.",
            "Topics in vision science — memory, ensemble coding, numerical cognition, "
            "saliency, color perception, search, and pattern recognition — map "
            "directly onto common challenges in visualization research. Building on "
            "the growing interest from both communities, this second biennial workshop "
            "used the affordances of a hybrid conference to bring new researchers into "
            "IEEE VIS and give diverse voices a platform.",
        ],
        "people": [{
            "heading": "Keynote speakers",
            "items": [
                {"name": "Keisuke Fukuda", "affil": "University of Toronto Mississauga",
                 "role": "Keynote",
                 "talk_title": "Dilemma of visual working memory: visual working memory gets distorted when used for perceptual comparisons",
                 "link": "https://fukudalab.org/",
                 "bio": ["How do we look for a friend on a crowded street? Many theories "
                         "propose that we hold a memory representation of the friend in "
                         "visual working memory and compare it against the individuals we "
                         "see. This talk demonstrates that working memory representations "
                         "get distorted when used for perceptual comparisons, especially "
                         "when new inputs are subjectively similar to the remembered item, "
                         "and that the effect occurs for both simple and complex stimuli."]},
                {"name": "Jiaying Zhao", "affil": "University of British Columbia",
                 "role": "Keynote",
                 "talk_title": "Attentional and Perceptual Biases of Climate Change",
                 "link": "https://zhaolab.psych.ubc.ca/",
                 "bio": ["Climate change is the most significant global challenge facing "
                         "humanity, yet many remain skeptical despite unequivocal "
                         "evidence. This talk discusses attentional and perceptual biases "
                         "that contribute to public polarization — differences in visual "
                         "processing driven by political orientation, exaggerated "
                         "perceptions of norms, and underestimation of emissions — and "
                         "proposes communication approaches such as visualization and "
                         "framing to mitigate them."]},
                {"name": "Todd Horowitz", "affil": "National Cancer Institute, NIH",
                 "role": "Keynote",
                 "talk_title": "Towards a science of visual health risk communication",
                 "bio": ["Communicating quantitative information about risk is central to "
                         "cancer control and to medicine generally, yet even highly "
                         "educated people struggle with probabilistic health information "
                         "delivered verbally. The shift to graphic representations has "
                         "helped, but the science of health graphics is largely "
                         "atheoretical. This talk argues for a science of visual risk "
                         "communication that draws on psychophysics, cognitive psychology, "
                         "and visualization."]},
            ],
        }],
        "talks": [{
            "heading": "Paper presentations",
            "items": [
                {"title": "Effects of direct color-concept associations on interpretations of colormap information visualizations"},
                {"title": "Show or Tell? Visual and Verbal Representations Bias Position Recall"},
                {"title": "Different Visualizations of Machine Learning Outputs Influence the Speed and Accuracy of User Evaluations"},
                {"title": "Illusory Area Perception in Bubble Plots"},
                {"title": "Visualization Using Field of Light Displays: Opportunities and New Questions"},
                {"title": "How Not to Study a Visualization"},
            ],
        }],
        "schedule": {
            "heading": "Workshop program",
            "caption": "All times US Central. Paper talks were pre-recorded with live Q&amp;A.",
            "rows": [
                {"time": "8:00", "what": "Session: paper presentations", "kind": "admin"},
                {"time": "8:00", "what": "Opening remarks", "kind": "admin"},
                {"time": "8:05", "what": "Effects of direct color-concept associations on interpretations of colormap information visualizations", "kind": "talk"},
                {"time": "8:15", "what": "Show or Tell? Visual and Verbal Representations Bias Position Recall", "kind": "talk"},
                {"time": "8:25", "what": "Different Visualizations of Machine Learning Outputs Influence the Speed and Accuracy of User Evaluations", "kind": "talk"},
                {"time": "8:35", "what": "Illusory Area Perception in Bubble Plots", "kind": "talk"},
                {"time": "8:45", "what": "Visualization Using Field of Light Displays: Opportunities and New Questions", "kind": "talk"},
                {"time": "8:55", "what": "How Not to Study a Visualization", "kind": "talk"},
                {"time": "9:05", "what": "Paper talk panel", "kind": "panel"},
                {"time": "9:15", "what": "Towards a science of visual health risk communication — Todd Horowitz", "kind": "keynote"},
                {"time": "9:30", "what": "Break, recruiting, and social (Discord)", "kind": "break"},
                {"time": "10:00", "what": "Session: invited speakers and workshopping", "kind": "admin"},
                {"time": "10:00", "what": "Welcome back", "kind": "admin"},
                {"time": "10:01", "what": "Dilemma of visual working memory — Keisuke Fukuda", "kind": "keynote"},
                {"time": "10:16", "what": "Attentional and Perceptual Biases of Climate Change — Jiaying Zhao", "kind": "keynote"},
                {"time": "10:31", "what": "Invited speaker panel", "kind": "panel"},
                {"time": "10:55", "what": "Workshopping introduction", "kind": "admin"},
                {"time": "11:00", "what": "Workshopping session (Zoom breakout rooms)", "kind": "panel"},
                {"time": "11:25", "what": "Closing remarks and recruiting", "kind": "admin"},
            ],
        },
    },

    # ------------------------------------------------------------------ 2023 VIS
    {
        "slug": "2023-vis",
        "year": 2023,
        "series": "VIS",
        "label": "IEEE VIS 2023 workshop",
        "name": "On Novel Directions in Vision Science and Visualization Research",
        "theme": "The third biennial workshop, in Melbourne, with three invited speakers and a memorial session for Steve Palmer.",
        "date": "October 23, 2023",
        "date_iso": "2023-10-23",
        "location": "Melbourne, Australia",
        "venue": "IEEE VIS 2023",
        "edition": "3rd VIS workshop",
        "time": "14:00 – 17:00 AEDT",
        "status": "past",
        "about": [
            "Interdisciplinary research in vision science and visualization aims to "
            "provide a better scientific understanding of how people interpret "
            "visualized data. By studying the cognitive processes involved in visual "
            "perception, visualization researchers gain insight into designing "
            "visualizations that meet user goals.",
            "Topics from vision science — memory, ensemble coding, numerical cognition, "
            "color perception, and pattern recognition — map directly to common "
            "challenges in visualization research. At the same time, engaging with "
            "visualization exposes vision scientists to novel challenges and creates "
            "potential for tackling well-known questions with new methods.",
            "Through a multi-stage format, the workshop provided a platform for diverse "
            "voices to be heard and new collaborations to be formed.",
        ],
        "people": [{
            "heading": "Invited speakers",
            "items": [
                {"name": "Steve Most", "affil": "University of New South Wales",
                 "role": "Invited speaker",
                 "bio": ["Associate Professor of Psychology at UNSW, where he directs the "
                         "Motivated Attention and Perception Lab. He and his team use "
                         "behavioural and physiological measures to understand how "
                         "attention, motivation, and emotion shape perception and memory. "
                         "He is best known for his work on inattentional blindness and "
                         "emotion-induced blindness, and co-authored (with Marvin Chun) a "
                         "textbook on Cognition published by Oxford University Press."]},
                {"name": "Kim Curby", "affil": "Macquarie University",
                 "role": "Invited speaker",
                 "bio": ["Associate Professor in the School of Psychological Sciences at "
                         "Macquarie University and Deputy Director of the Macquarie "
                         "University Performance &amp; Expertise Research Centre. Her "
                         "research focuses on the mechanistic basis of visually based "
                         "expertise, and on the extent to which visual learning permeates "
                         "even the most basic cognitive functions."]},
                {"name": "Barton Anderson", "affil": "University of Sydney",
                 "role": "Invited speaker",
                 "bio": ["Professor of Psychology at the University of Sydney, working on "
                         "mid-level vision: perceptual organization, segmentation, "
                         "grouping, and the recovery of surface attributes such as color "
                         "and shape. Much of his recent work concerns the perception of "
                         "three-dimensional shape."]},
            ],
        }],
        "schedule": {
            "heading": "Workshop program",
            "caption": "All times Australian Eastern Daylight Time.",
            "rows": [
                {"time": "14:00", "what": "Opening remarks", "kind": "admin"},
                {"time": "14:05", "what": "Invited talk + Q&amp;A — Steve Most", "kind": "keynote"},
                {"time": "14:30", "what": "Short paper talk + Q&amp;A", "kind": "talk"},
                {"time": "14:42", "what": "Lightning talks", "kind": "talk"},
                {"time": "14:59", "what": "Mingling and brainstorming", "kind": "break"},
                {"time": "15:15", "what": "Coffee break", "kind": "break"},
                {"time": "15:45", "what": "Invited talk + Q&amp;A — Kim Curby", "kind": "keynote"},
                {"time": "16:10", "what": "Invited talk + Q&amp;A — Barton Anderson", "kind": "keynote"},
                {"time": "16:35", "what": "Steve Palmer memorial — presented by Karen Schloss", "kind": "panel"},
                {"time": "16:55", "what": "Concluding remarks", "kind": "admin"},
            ],
        },
        "notes": [
            "The workshop included a memorial session for Steve Palmer, whose work on "
            "perceptual organization and color underpins much of what the visualization "
            "community now takes for granted. Karen Schloss presented the session.",
        ],
    },

    # ------------------------------------------------------------------ 2024 VSS
    {
        "slug": "2024-vss",
        "year": 2024,
        "series": "VSS",
        "label": "VSS 2024 satellite event",
        "name": "Visualization Meets Vision Science",
        "theme": "An evening satellite event at VSS with two invited speakers and a poster session.",
        "date": "May 19, 2024",
        "date_iso": "2024-05-19",
        "location": "St. Pete Beach, Florida",
        "venue": "Vision Sciences Society Annual Meeting",
        "edition": "Satellite event",
        "time": "7:30 PM · Banyan / Citrus",
        "status": "past",
        "about": [
            "VisXVision returned to VSS for an evening satellite event covering new "
            "research at the intersection of vision science and visualization. The "
            "session paired two invited speakers with a poster session for abstracts "
            "submitted by the community.",
        ],
        "people": [{
            "heading": "Invited speakers",
            "items": [
                {"name": "Jessica Witt", "affil": "Colorado State University",
                 "role": "Invited speaker",
                 "bio": ["PI of the Witt Data Visualization Lab and Professor of "
                         "Psychology at Colorado State University. She earned her PhD "
                         "from the University of Virginia in 2007 and has been at CSU "
                         "since 2012. She won the APA Distinguished Scientific Award for "
                         "Early Career Contribution to Psychology, the Janet Taylor "
                         "Spence Award from APS, and the Steve Yantis Early Career Award "
                         "from the Psychonomic Society. Her current research focuses on "
                         "basic graph design and the understanding of uncertainty, with "
                         "applications to medical decisions, health disparities, and "
                         "climate and weather prediction."]},
                {"name": "Keisuke Fukuda", "affil": "University of Toronto Mississauga",
                 "role": "Invited speaker",
                 "bio": ["Dr. Fukuda studies how people select goal-related information "
                         "from a plethora of irrelevant information (selective "
                         "attention), represent and manipulate it (working memory), and "
                         "store and retrieve it later (long-term memory). He combines "
                         "experimental psychophysics with electrophysiological recordings, "
                         "computational modeling, and an individual-differences approach."]},
            ],
        }],
    },

    # ------------------------------------------------------------------ 2026 VSS
    {
        "slug": "2026-vss",
        "year": 2026,
        "series": "VSS",
        "label": "VSS 2026 satellite event",
        "name": "Visualization Meets Vision Science",
        "theme": "Two keynotes and five lightning talks at the Vision Sciences Society annual meeting.",
        "date": "May 17, 2026",
        "date_iso": "2026-05-17",
        "location": "Vision Sciences Society Annual Meeting",
        "venue": "VSS 2026",
        "edition": "Satellite event",
        "time": "12:30 – 2:30 PM",
        "status": "past",
        "about": [
            "VisXVision returned to VSS for a two-hour satellite event with two "
            "keynote speakers and five lightning talks, covering the latest work at "
            "the intersection of vision science and data visualization research.",
        ],
        "people": [{
            "heading": "Keynote speakers",
            "items": [
                {"name": "Judy Fan", "affil": "Stanford University",
                 "role": "Keynote",
                 "bio": ["Assistant Professor of Psychology at Stanford University. Her "
                         "CogTools Lab aims to reverse engineer the human cognitive "
                         "toolkit — in particular, how people use physical "
                         "representations of thought to learn, communicate, and solve "
                         "problems. The lab combines approaches from cognitive science, "
                         "computational neuroscience, and artificial intelligence."]},
                {"name": "Michael A. Cohen", "affil": "Amherst College",
                 "role": "Keynote",
                 "bio": ["Assistant Professor in the Department of Psychology and the "
                         "Program in Neuroscience at Amherst College. His research "
                         "focuses on the limits of perception, memory, and cognition "
                         "using fMRI, EEG, psychophysics, and computational modeling, "
                         "asking what the capacity of visual cognition is and what the "
                         "bandwidth of perceptual experience might be."]},
            ],
        }],
    },

    # ------------------------------------------------------------------ 2026 VIS
    {
        "slug": "2026-vis",
        "year": 2026,
        "series": "VIS",
        "label": "IEEE VIS 2026 workshop",
        "name": "Leveraging Vision Science Approaches to Ground Theory, Methods, and Reliability of Visualization",
        "theme": "Back at IEEE VIS after three years, with a keynote, two paper sessions, lightning talks, and a panel.",
        "date": "November 9, 2026",
        "date_iso": "2026-11-09",
        "location": "Boston, Massachusetts",
        "venue": "IEEE VIS 2026",
        "room": "Hall Essex South",
        "edition": "4th VIS workshop",
        "time": "8:00 – 11:30 AM EST",
        "ics": "visxvision-2026.ics",
        "ics_start": "20261109T130000Z",
        "ics_end": "20261109T163000Z",
        "status": "current",
        "about": [
            "VisXVision focuses on contributions relating vision science — human "
            "perception and cognition — to all areas of visualization. We believe the "
            "field needs at least two things to stay well-grounded: new ideas, and "
            "confidence that those ideas hold up.",
            "To support both, we accept two kinds of submission: research and position "
            "papers, and replication-focused papers that retest whether prior "
            "perceptual and cognitive findings about visualization replicate. "
            "Submissions are short papers of up to four pages, excluding references; "
            "length should be commensurate with the contribution.",
        ],
        "organizers": True,
        "people": [{
            "heading": "Keynote",
            "items": [
                {"name": "Zoya Bylinskii", "affil": "Perceptual Insights Inc.",
                 "role": "Keynote",
                 "talk_title": "Navigating the Interdisciplinary Forest",
                 "link": "http://zoyathinks.com/",
                 "bio": ["Founder of Perceptual Insights Inc. Previously she led "
                         "scientific evaluation for Adobe's Firefly suite of generative "
                         "imaging and video models. She was a 2023 Adobe Founder's Award "
                         "recipient, a 2018 EECS Rising Star, a 2016 Adobe Research "
                         "Fellow, and an NSERC Postgraduate Scholar. Her expertise lies at "
                         "the interface of human perception and cognition, machine "
                         "learning, and human-computer interaction, with applications to "
                         "photography, graphic design, readability, and generative AI."],
                 "abstract": "As a scientist at the intersection of computer science and "
                             "human perception — from grad school, through industry jobs, "
                             "to running my own company — my interdisciplinarity has "
                             "propelled me throughout my career. In this talk I'll share "
                             "my interdisciplinary career path, the various turns I took, "
                             "and the learnings I made along the way: early work on the "
                             "memorability and effectiveness of visualizations, and "
                             "contributions to crowdsourcing perception data. Today I run "
                             "evaluations for generative AI models — a perfect synergy of "
                             "my past experiences. The interdisciplinary scientist today "
                             "has the best foundations to thrive in our quickly evolving "
                             "world."},
            ],
        }],
        "panel": {
            "heading": "Panel",
            "eyebrow": "Panel",
            "compact": True,
            "sub": "Ways to Ground Theory, Methods, and Reliability of Visualization · 10:30 – 11:30 AM",
            "items": [
                {"name": "Zoya Bylinskii", "affil": "Perceptual Insights Inc.", "link": "http://zoyathinks.com/"},
                {"name": "Sandra Bae", "affil": "University of Utah", "link": "https://sandrabae.github.io/"},
                {"name": "Michael Correll", "affil": "Northeastern University", "link": "https://correll.io/"},
                {"name": "Zach Cutler", "affil": "University of Minnesota", "link": "https://zach-cutler.com/"},
                {"name": "Lonni Besançon", "affil": "Linköping University · remote", "link": "https://lonnibesancon.me/"},
            ],
        },
        "talks": [
            {
                "heading": "Paper session 1",
                "sub": "8:55 – 9:20 AM",
                "items": [
                    {"title": "How Title Framing Influences Pattern Identification in Line Charts?"},
                    {"title": "Visual Embellishments are Potential Distractions in Double-Column Reading"},
                    {"title": "More Accurate, Less Human: Gestalt Grouping in Vision Models"},
                ],
            },
            {
                "heading": "Lightning talks",
                "sub": "9:20 – 9:30 AM",
                "items": [
                    {"title": "High-Level Comprehension Across Individual Differences: Viewer's Background and Visualization Literacy",
                     "authors": "Tapendra Pandey"},
                    {"title": "Toward a Continuous Space of Visual Representations Through Composition",
                     "authors": "Fuling Sun"},
                    {"title": "Physicalizations as Cognitive Instruments",
                     "authors": "Sandra Bae"},
                ],
            },
            {
                "heading": "Paper session 2",
                "sub": "10:00 – 10:30 AM",
                "note": "Replication-focused papers.",
                "items": [
                    {"title": "Can a Neural Encoding Model Replicate an fMRI Visualization Study?"},
                    {"title": "Ten Years Later: Replicating Two Color Discrimination Studies"},
                    {"title": "Are Average Estimates in Line Graphs Biased Toward Areas of Higher Variability?"},
                    {"title": "Evaluating Just Noticeable Differences in Layered Opacity Visualizations"},
                ],
            },
        ],
        "schedule": {
            "heading": "Program and schedule",
            "caption": "Monday, November 9, 2026 · Hall Essex South · all times EST",
            "rows": [
                {"time": "8:00", "what": "Welcome and opening remarks", "kind": "admin"},
                {"time": "8:00 – 8:55", "what": "Keynote — Zoya Bylinskii, <em>Navigating the Interdisciplinary Forest</em>", "kind": "keynote"},
                {"time": "8:55 – 9:30", "what": "Paper session 1, followed by lightning talks", "kind": "talk"},
                {"time": "9:30 – 10:00", "what": "Coffee break", "kind": "break"},
                {"time": "10:00 – 10:30", "what": "Paper session 2 (replication papers)", "kind": "talk"},
                {"time": "10:30 – 11:30", "what": "Panel — <em>Ways to Ground Theory, Methods, and Reliability of Visualization</em>", "kind": "panel"},
                {"time": "11:30", "what": "Closing remarks", "kind": "admin"},
            ],
        },
        "cfp": {
            "intro": [
                "All submissions should be formatted in the VGTC conference paper "
                "style. Suitable templates, in LaTeX and Word, can be downloaded from "
                "the <a href='https://tc.computer.org/vgtc/publications/conference/'>VGTC publications page</a>. The submission itself must be a PDF. "
                "Authors may choose to reveal their names (single-blind) or submit "
                "anonymously (double-blind).",
                "To submit, create an account in <a href='https://new.precisionconference.com/user/login'>PCS paper submission system</a> and choose VGTC → VIS 2026 → "
                "VIS 2026 VisXVision. Please clarify whether you are submitting a "
                "research/position-focused or a replication-focused paper.",
                "We plan to publish accepted papers in the IEEE digital library, "
                "including the assignment of DOIs to individual papers. Authors can "
                "optionally submit non-archival papers that are not included in the "
                "proceedings.",
            ],
            "dates": [
                ("Deadline for submission", "July 21, 2026 (AoE)"),
                ("Notification of acceptance", "July 31, 2026"),
                ("Deadline for revision", "August 14, 2026 (AoE)"),
                ("Final notification", "August 18, 2026"),
            ],
            "types": [
                {
                    "name": "Research and position papers",
                    "body": "VisXVision covers all areas of the intersection between "
                            "vision science and visualization research. We invite "
                            "research papers that apply psychological theories to "
                            "visualization challenges, or that use visualization as a "
                            "lens to study human perception. Preliminary results, novel "
                            "theoretical frameworks, and cross-disciplinary case studies "
                            "are all welcome, as are position papers that lay out open "
                            "directions.",
                    "topics": [
                        "Ensemble coding and scene statistics",
                        "Color perception",
                        "Affective cognition",
                        "Visual foraging and saliency",
                        "Peripheral vision and responsive visualization",
                        "Memorability and recall",
                        "Gestalt, grouping, and segmentation",
                        "Visualization psychology theories and models",
                    ],
                },
                {
                    "name": "Replication papers",
                    "body": "Replication papers are dedicated to verifying existing "
                            "findings in visualization research. We encourage "
                            "replications that confirm or challenge past results in the "
                            "VIS literature: direct or conceptual replications of "
                            "previously published papers, including user studies, "
                            "perceptual experiments, and systems or data benchmarks.",
                    "topics": [
                        "Replicating color perception behaviors in multi-class scatterplots",
                        "Replicating the \u201ceffectiveness of visual channels\u201d hierarchy",
                        "Verification of the truncated y-axis bias",
                        "Reproducing inattentional blindness in dynamic charts",
                        "Reproducing performance improvements of a visualization technique",
                    ],
                },
            ],
            "details": {
                "summary": "A preliminary replication study guideline",
                "intro": "For those new to replication work, we suggest the following standard.",
                "items": [
                    ("Shareable materials and platform",
                     "Use <a href=\"https://revisit.dev/\">reVISit</a> as the primary "
                     "platform for developing and hosting replication studies. reVISit "
                     "is an open-source framework designed for web-based visualization "
                     "experiments, keeping the study modular, shareable, and reproducible."),
                    ("Pre-experimental rigor",
                     "Determine the sample size required to detect the original effect "
                     "size with at least 80% power, and document your hypothesis, "
                     "stimulus design, and exclusion criteria on a platform such as OSF "
                     "before the study begins."),
                    ("Stimuli and environmental control",
                     "For a direct replication, reproduce the visual angle, luminance, "
                     "and resolution of the original study as closely as possible. For a "
                     "conceptual replication, you may update the stimuli or design "
                     "structure while maintaining the underlying task."),
                    ("Analysis and comparison",
                     "If your results differ from the original, analyze potential "
                     "moderators such as participant demographics, display technology, or "
                     "data distribution. Where possible, avoid reporting simply "
                     "\u201csuccess\u201d or \u201cfailure\u201d on the basis of p-values; "
                     "compare effect sizes against the original."),
                    ("Reporting null results",
                     "A replication that fails to find the original effect is a "
                     "significant contribution. It prevents the community from "
                     "over-generalizing ghost effects and encourages refinement of the "
                     "original theory. We evaluate replication papers on the quality and "
                     "transparency of the process, not on the significance of the outcome."),
                ],
            },
        },
    },
]

RESEARCH_PROCEEDINGS = [
    {
        "title": "Ten Years Later: Replicating Two Color Discrimination Studies",
        "url": "https://arxiv.org/abs/2608.24789",
        "kind": "Replication",
        "authors": "Shadmaan Hye, Andrew M. McNutt, Katherine E. Isaacs",
    },
    {
        "title": "Are Average Estimates in Line Graphs Biased Toward Areas of Higher Variability?",
        "url": "https://arxiv.org/abs/2611.19601",
        "kind": "Replication",
        "authors": "Sheng Long",
    },
    {
        "title": "Evaluating Just Noticeable Differences in Layered Opacity Visualizations",
        "url": "https://arxiv.org/abs/2610.04192",
        "kind": "Replication",
        "authors": "Caterina Ponti, Shano Liang, Lane Harrison, Alark Joshi",
    },
    {
        "title": "Can a Neural Encoding Model Replicate an fMRI Visualization Study?",
        "url": "https://arxiv.org/abs/2609.15685",
        "kind": "Replication",
        "authors": "Erfan Nasirzadeh Orang, Zack While",
    },
    {
        "title": "How Title Framing Influences Pattern Identification in Line Charts?",
        "url": "https://arxiv.org/abs/2609.17455",
        "kind": "Research",
        "authors": "Jasmine Lim, Tapendra Pandey, Arran Zeyu Wang, Sungahn Ko, Ghulam Jilani Quadri",
    },
    {
        "title": "Visual Embellishments are Potential Distractions in Double-Column Reading",
        "url": "https://arxiv.org/abs/2609.22477",
        "kind": "Research",
        "authors": "Songwen Hu, Chase Stokes, Marti Hearst, Cindy Xiong Bearfield",
    },
    {
        "title": "More Accurate, Less Human: Gestalt Grouping in Vision Models",
        "url": "https://arxiv.org/abs/2608.10195",
        "kind": "Research",
        "authors": "Sudhanva Manjunath Athreya, Sai Phani Kumar Malladi",
    },
]

RESEARCH_RECENT = [
    ("A Novel Lens on Metacognition in Visualization",
     "https://dl.acm.org/doi/full/10.1145/3706598.3714400"),
    ("Affective Color Scales for Colormap Data Visualizations",
     "https://ieeexplore.ieee.org/abstract/document/11273003"),
    ("Bridging Network Science and Vision Science: Mapping Perceptual Mechanisms to Network Visualization Tasks",
     "https://ieeexplore.ieee.org/abstract/document/10884913"),
    ("Characterizing Visualization Perception with Psychological Phenomena: Uncovering the Role of Subitizing in Data Visualization",
     "https://ieeexplore.ieee.org/abstract/document/11261851"),
    ("Perceptual and Cognitive Foundations of Information Visualization",
     "https://www.annualreviews.org/content/journals/10.1146/annurev-vision-110323-110009"),
    ("Tell Me Without Telling Me: Two-Way Prediction of Visualization Literacy and Visual Attention",
     "https://ieeexplore.ieee.org/abstract/document/11270014"),
    ("The Hue-Man Factor: An Empirical Evaluation of Visualization Perception and Accessibility Across Color Vision Profiles",
     "https://ieeexplore.ieee.org/abstract/document/11268348")
]

RESEARCH_PAST = [
    ("Ensembles and Scene Statistics", [
        ("The Nature of Correlation Perception in Scatterplots",
         "https://visxvision.com/wp-content/uploads/2017/08/correl-pbr-b-rr.pdf"),
        ("On the Prospects for a Science of Visualization",
         "https://visxvision.com/wp-content/uploads/2017/08/sciofvis-rr.pdf"),
        ("The Perception of Correlation in Scatterplots",
         "https://visxvision.com/wp-content/uploads/2017/08/correl-rb.pdf"),
        ("Perception of Average Value in Multiclass Scatterplots",
         "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4007001/"),
        ("Four Types of Ensemble Coding in Data Visualizations",
         "http://jov.arvojournals.org/article.aspx?articleid=2504104"),
        ("Ranking Visualizations of Correlation Using Weber’s Law",
         "https://visxvision.com/wp-content/uploads/2017/08/06875978.pdf"),
        ("The Connected Scatterplot for Presenting Paired Time Series",
         "https://visxvision.com/wp-content/uploads/2017/08/harozkosara2016scatterplot.pdf"),
        ("Comparing Averages in Time Series Data",
         "https://visxvision.com/wp-content/uploads/2017/08/p1095-correll.pdf")
    ]),
    ("Peripheral Vision", [
        ("Capabilities and Limitations of Peripheral Vision",
         "https://visxvision.com/wp-content/uploads/2017/08/ruth_peripheral.pdf"),
    ]),
    ("Memorability & Recall", [
        ("What Makes a Visualization Memorable?",
         "http://ieeexplore.ieee.org/abstract/document/6634103/"),
        ("Beyond Memorability",
         "https://vcg.seas.harvard.edu/content/3-publications/20150101-beyond-memorability-visualization-recognition-and-recall/2015_beyond.pdf"),
        ("ISOTOPE Visualization – Working Memory, Performance, and Engagement with Pictographics",
         "https://visxvision.com/wp-content/uploads/2017/08/p1191-haroz.pdf")
    ]),
    ("Color Perception", [
        ("Modeling Color Differences for Visualization Design",
         "http://cmci.colorado.edu/visualab/papers/colordiff_vis2017.pdf")
    ]),
    ("Affective Cognition", [
        ("Influencing Visual Judgement through Affective Priming",
         "https://visxvision.com/wp-content/uploads/2017/08/p2949-harrison.pdf")
    ]),
    ("Grouping and Segmentation", [
        ("Redundant Encoding Strengthens Segmentation and Grouping in Visual Displays of Data",
         "https://visxvision.com/wp-content/uploads/2017/08/nothelfer-gleicher-franconeri-jep-hpp-2017.pdf"),
        ("Perceptual Biases in Font Size as a Data Encoding",
         "https://visxvision.com/wp-content/uploads/2017/08/07968319.pdf")
    ]),
    ("Motion and Animation", [
        ("The Not-so-Staggering Effect of Staggered Animated Transitions on Visual Tracking",
         "https://visxvision.com/wp-content/uploads/2017/08/06876010.pdf"),
        ("Obscuring Length Changes During Animated Motion",
         "https://visxvision.com/wp-content/uploads/2017/08/siggraph-04-hrv.pdf")
    ]),
    ("Perception – Theories and Models", [
        ("Internal vs. External Information in Visual Perception",
         "https://visxvision.com/wp-content/uploads/2017/08/sg02-rr.pdf"),
        ("The Management of Visual Attention in Graphic Displays",
         "https://visxvision.com/wp-content/uploads/2017/08/mgmtvisattn-rr.pdf"),
        ("The Modeling and Control of Visual Perception",
         "https://visxvision.com/wp-content/uploads/2017/08/imocs-rr.pdf"),
        ("From Vision Science to Data Science: Applying Perception to Problems in Big Data",
         "https://visxvision.com/wp-content/uploads/2017/08/changetal.pdf")
    ])
]

RESEARCH_MORE_URL = "http://visperception.com/"
RESEARCH_CONTACT = "visxvision@gmail.com"
