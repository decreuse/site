# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os

# -- Project information -----------------------------------------------------

project = "L. Decreusefond"
copyright = "2019-2026, L. Decreusefond"
author = "L. Decreusefond"
release = "2.0"

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.mathjax",
    "sphinx.ext.intersphinx",
    "sphinx_copybutton",
    "sphinx_design",
    "myst_parser",
]


source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

templates_path = ["_templates"]

exclude_patterns = [
    "**.ipynb_checkpoints",
    "**/.auctex-auto",
    "latex.rst_old",
    "**/*.rst_old",
    "Thumbs.db",
    ".DS_Store",
]

language = "en"

myst_enable_extensions = ["dollarmath", "amsmath", "deflist", "colon_fence"]

# -- Math ---------------------------------------------------------------------

# MathJax is served from _static/vendor rather than a CDN, so rendering maths
# costs the reader no third-party request.
mathjax_path = "vendor/mathjax/tex-mml-chtml.js"


mathjax3_config = {
    "tex": {
        "inlineMath": [["\\(", "\\)"], ["$", "$"]],
        "displayMath": [["\\[", "\\]"], ["$$", "$$"]],
        "processEscapes": True,
        "macros": {
            "R": "\\mathbb{R}",
            "N": "\\mathbb{N}",
            "E": "\\mathbf{E}",
            "P": "\\mathbf{P}",
        },
    },
}

# -- Options for HTML output -------------------------------------------------

# Theme is selectable so alternatives can be built side by side:
#   SITE_THEME=furo sphinx-build -b html source build/html
html_theme = os.environ.get("SITE_THEME", "shibuya")

html_title = "L. Decreusefond"
html_short_title = "L. Decreusefond"
html_static_path = ["_static"]
# Colours are selectable too: spectrum, crimson or terracotta (palette-*.css).
#   SITE_PALETTE=spectrum make html
site_palette = os.environ.get("SITE_PALETTE", "terracotta")
html_css_files = [
    "vendor/inter/inter.css",
    f"palette-{site_palette}.css",
    "custom.css",
]
html_favicon = "_static/tp_ipp.png"
html_show_sphinx = False
html_copy_source = False
html_show_sourcelink = False
html_last_updated_fmt = "%d %B %Y"

_common_context = {
    "hal_url": "https://cv.archives-ouvertes.fr/laurent-decreusefond",
    "orcid_url": "https://orcid.org/0000-0002-8964-0957",
    "arxiv_url": "https://arxiv.org/a/0000-0002-8964-0957.html",
    "scholar_url": "https://scholar.google.com/citations?user=1qx9NboAAAAJ&hl=fr",
}

if html_theme == "furo":
    html_theme_options = {
        "sidebar_hide_name": False,
        "navigation_with_keys": True,
        "top_of_page_buttons": [],
        "light_css_variables": {
            "color-brand-primary": "#1a4f7a",
            "color-brand-content": "#1a4f7a",
            "font-stack": "Inter, -apple-system, BlinkMacSystemFont, "
            "'Segoe UI', Helvetica, Arial, sans-serif",
            "font-stack--monospace": "'JetBrains Mono', SFMono-Regular, Menlo, monospace",
        },
        "dark_css_variables": {
            "color-brand-primary": "#7fb3d9",
            "color-brand-content": "#7fb3d9",
        },
        "footer_icons": [
            {
                "name": "ORCID",
                "url": _common_context["orcid_url"],
                "html": "",
                "class": "fa-brands fa-orcid",
            },
        ],
    }
elif html_theme == "shibuya":
    html_theme_options = {
        "accent_color": {"crimson": "ruby"}.get(site_palette, "blue"),
        "globaltoc_expand_depth": 1,
        "github_url": "https://github.com/decreuse/site",
        "nav_links": [
            {"title": "Research", "url": "Research/research"},
            {"title": "Teaching", "url": "Teaching/teaching"},
            {"title": "Publications", "url": "publications"},
            {"title": "Contact", "url": "contact"},
        ],
    }

html_context = _common_context

# -- Link checking ------------------------------------------------------------

linkcheck_ignore = [
    r"https?://localhost.*",
    r"https?://.*\.lxc\.enst\.fr.*",
]
linkcheck_timeout = 15
linkcheck_retries = 2
linkcheck_anchors = False
