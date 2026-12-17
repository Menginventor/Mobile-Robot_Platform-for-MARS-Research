#!/usr/bin/env python3
"""
Build script for the MARS Research Documentation GitHub Pages site.
Compiles the 3 Revision 2.2 Markdown documents in docs/ into static HTML pages
with interactive navigation, search, dark mode, and publication-grade A4 PDF export.
"""

from __future__ import annotations

import html
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote
import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
PDF_DIR = ROOT / "pdf"

REVISION = "2.3"
ASSET_VER = "2.3.6"
DOC_STATUS = "Working Draft"
SYSTEM_NAME = "Mobile Robot Platform for Multi-Agent Robotic System Research"
ORGANIZATION = "BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC"
UPDATED_DATE = "2026-12-18"

DOCUMENTS = [
    {
        "slug": "business-analysis",
        "code": "DOC-01 / BA",
        "short_nav": "01 Business Analysis",
        "title": "Business Analysis Process Worksheet",
        "md_file": "business-analysis.md",
        "html_file": "business-analysis.html",
        "pdf_file": f"pdf/01-business-analysis-rev{REVISION}.pdf",
        "summary": (
            "Defines organizational business objectives (BO1–BO2), problem analysis (BP1–BP3), "
            "trade-space factors, desired future capabilities (FC1–FC10), preliminary CONOPS "
            "(OC1–OC12), life-cycle concepts (LC1–LC9), and selection of the Modular and "
            "Extensible Robotic Architecture (ASC3)."
        ),
        "highlights": ["BO1–BO2", "BP1–BP3", "FC1–FC10", "ASC1–ASC4 (ASC3 Preferred)"],
    },
    {
        "slug": "stakeholder-requirements",
        "code": "DOC-02 / StRS",
        "short_nav": "02 Stakeholder Req.",
        "title": "Stakeholder Needs and Requirements Definition Process Worksheet",
        "md_file": "stakeholder-requirements.md",
        "html_file": "stakeholder-requirements.html",
        "pdf_file": f"pdf/02-stakeholder-requirements-rev{REVISION}.pdf",
        "summary": (
            "Identifies stakeholders (ST1–ST5), context of use, user–system interactions "
            "(UI-01–UI-09), consolidated needs (DSN-01–DSN-24), representative scenarios "
            "(SCN-01–SCN-13), prioritized stakeholder requirements (STR-01–STR-32), "
            "constraints (SC-01–SC-05), and Critical Performance Measures (CPM-01–CPM-07)."
        ),
        "highlights": ["ST1–ST5", "DSN-01–24", "STR-01–32", "CPM-01–07"],
    },
    {
        "slug": "system-requirements",
        "code": "DOC-03 / SyRS",
        "short_nav": "03 System Req. (SyRS)",
        "title": "System Requirements Specification (SyRS)",
        "md_file": "system-requirements.md",
        "html_file": "system-requirements.html",
        "pdf_file": f"pdf/03-system-requirements-rev{REVISION}.pdf",
        "summary": (
            "Transforms stakeholder requirements into technical system elements (SE-01–SE-10), "
            "system functions (SF-01–SF-28), constraints & quality characteristics (SC, QC, CR), "
            "176 categorized system requirements (SYS-*), full traceability matrices, verification "
            "cases (VC-*), and Critical Performance Parameters (CPP-01–CPP-10)."
        ),
        "highlights": ["SE-01–10", "SF-01–28", "176 SYS Req.", "CPP-01–10"],
    },
    {
        "slug": "system-architecture",
        "code": "DOC-04 / SAD",
        "short_nav": "04 System Arch. (SAD)",
        "title": "System Architecture Description (SAD)",
        "revision": "1.0",
        "status": "Working Draft",
        "md_file": "system-architecture.md",
        "html_file": "system-architecture.html",
        "pdf_file": "pdf/04-system-architecture-rev1.0.pdf",
        "summary": (
            "ISO/IEC/IEEE 42010:2022 conformant Architecture Description defining Stakeholder "
            "Perspectives (SP-01–06), interrogative Concerns (AC-01–08), Aspects (ASP-01–07), "
            "7 versioned Viewpoints & Views (VP/VW-01–07), 14 View Components (VCMP-01–14), "
            "Correspondences (CM/COR), 3+1 PCB stack, and 176-requirement milestone allocation."
        ),
        "highlights": ["ISO 42010:2022", "SP/AC/ASP", "VP/VW-01–07", "3+1 PCB Stack"],
    },
    {
        "slug": "architecture-decisions",
        "code": "DOC-05 / ADR",
        "short_nav": "05 Arch. Decisions (ADR)",
        "title": "Architecture Decision Records (ADR)",
        "revision": "1.0",
        "status": "Working Draft",
        "md_file": "architecture-decisions.md",
        "html_file": "architecture-decisions.html",
        "pdf_file": "pdf/05-architecture-decisions-rev1.0.pdf",
        "summary": (
            "ISO/IEC/IEEE 42010:2022 Clause 6.10 companion decision catalog recording ADR-01–10 "
            "with decision authority, constraints, rejected alternatives, trade-offs, "
            "inter-decision relationships, consequences, timestamps, and AD rationale."
        ),
        "highlights": ["ISO 42010 §6.10", "ADR-01–10", "Trade-Offs", "Decision Graph"],
    },
    {
        "slug": "system-design",
        "code": "DOC-06 / SDD",
        "short_nav": "06 System Design (SDD)",
        "title": "System Design Description (SDD) — PCB-01 & PCB-02",
        "revision": "0.1",
        "status": "Initial Draft",
        "md_file": "system-design.md",
        "html_file": "system-design.html",
        "pdf_file": "pdf/06-system-design-rev0.1.pdf",
        "summary": (
            "ISO/IEC/IEEE 15288 Clause 6.4.5 hardware design & SAD audit for Base Module PCB-01 "
            "(ESP32-S3-WROOM-1, 2x DRV8833, 6V/5A buck-boost, V_bat FETs, IMU, INA219, OLED, "
            "soft power & E-stop) and Smart Power Module PCB-02 (2S–3S BMS, BQ25792 parallel charger, "
            "HY2213 cell balancer, and autonomous OVP/UVP/OTP/OCP)."
        ),
        "highlights": ["PCB-01 & PCB-02", "SAD Audit", "ESP32-S3 Pinout", "2S–3S BMS/Charger"],
    },
]

ID_TOKEN_RE = re.compile(
    r"^(?:BO\d+|BP\d+|FC\d+|OC\d+|LC\d+|SC\d+|SLC-\d+|ASC\d+|ST\d+|UI-\d+|"
    r"SN-ST\d+-\d+|DSN-\d+|SCN-\d+|STR-\d+|SC-\d+|CPM-\d+|SE-\d+|"
    r"EE-\d+|IF-\d+|SF-\d+|QC-\d+|CR-\d+|SRC-\d+|SYS-[A-Z]+-\d+|"
    r"CPP-\d+|VC-[A-Z]+-\d+|AC-\d+|SP-\d+|ASP-\d+|VP-\d+|VW-\d+|"
    r"MK-\d+|LEG-\d+|VCMP-\d+|CM-\d+|COR-\d+|INC-\d+|ICD-[A-Z]+|"
    r"AUD-\d+|AE-\d+|IIF-\d+|ARCH-\d+|AEC-\d+|ADR-\d+|AR-\d+|MS-\d+|DOC-INFO)$"
)


def apply_strikethrough(text: str) -> str:
    """Convert GitHub-flavored ~~text~~ into <del>text</del>."""
    return re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)


def slugify(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = value.lower().strip()
    value = re.sub(r"[^\w\s-]", "", value)
    value = re.sub(r"[\s_]+", "-", value)
    return value.strip("-") or "section"


def strip_cover_header(md_text: str) -> str:
    """Remove the top title, metadata lines, and first horizontal rule so the styled cover replaces it."""
    lines = md_text.splitlines()
    idx = 0
    # Skip leading blank lines
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    # Skip H1 title
    if idx < len(lines) and lines[idx].startswith("# "):
        idx += 1
    # Skip metadata lines until first '---'
    for scan in range(idx, min(idx + 12, len(lines))):
        if lines[scan].strip() == "---":
            return "\n".join(lines[scan + 1 :]).lstrip("\n")
    return "\n".join(lines[idx:]).lstrip("\n")


def enhance_html(raw_html: str) -> tuple[str, list[tuple[int, str, str]], dict[str, int]]:
    """
    Post-process generated HTML:
    - Assign unique IDs to h2..h5 and extract TOC entries
    - Wrap tables in .table-wrap
    - Style ID badges and priority badges in table cells
    - Compute document statistics
    """
    toc_entries: list[tuple[int, str, str]] = []
    used_ids: dict[str, int] = {}

    def heading_repl(match: re.Match) -> str:
        level = int(match.group(1))
        inner = match.group(2).strip()
        plain = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        base_id = slugify(plain)
        count = used_ids.get(base_id, 0)
        used_ids[base_id] = count + 1
        hid = base_id if count == 0 else f"{base_id}-{count}"
        if level in (2, 3, 4):
            toc_entries.append((level, hid, plain))
        return f'<h{level} id="{hid}">{inner}</h{level}>'

    processed = re.sub(r"<h([2-5])>(.*?)</h\1>", heading_repl, raw_html, flags=re.DOTALL)

    # Wrap tables in scrollable container
    table_count = len(re.findall(r"<table>", processed))
    processed = processed.replace("<table>", '<div class="table-wrap"><table>')
    processed = processed.replace("</table>", "</table></div>")

    # Style first column IDs & priority cells inside tbody rows
    def row_repl(match: re.Match) -> str:
        row_html = match.group(0)
        cells = list(re.finditer(r"<td([^>]*)>(.*?)</td>", row_html, flags=re.DOTALL))
        if not cells:
            return row_html

        new_parts = []
        last_end = 0
        for idx, cm in enumerate(cells):
            new_parts.append(row_html[last_end : cm.start()])
            attrs = cm.group(1)
            content = cm.group(2).strip()
            plain = html.unescape(re.sub(r"<[^>]+>", "", content)).strip()

            if idx == 0:
                if ID_TOKEN_RE.match(plain):
                    content = f'<span class="id-badge">{html.escape(plain)}</span>'
                elif len(plain) > 18:
                    attrs = f'{attrs} class="wrap-col"'
            elif plain in ("P1", "P2", "P3"):
                cls = f"priority-{plain.lower()}"
                content = f'<span class="priority-badge {cls}">{plain}</span>'

            new_parts.append(f"<td{attrs}>{content}</td>")
            last_end = cm.end()
        new_parts.append(row_html[last_end:])
        return "".join(new_parts)

    processed = re.sub(r"<tr>\s*<td.*?</tr>", row_repl, processed, flags=re.DOTALL)

    stats = {
        "sections": sum(1 for lvl, _, _ in toc_entries if lvl in (2, 3)),
        "tables": table_count,
    }
    return processed, toc_entries, stats


def build_nav_links(active_slug: str | None) -> str:
    links = []
    for doc in DOCUMENTS:
        cls = ' class="active"' if doc["slug"] == active_slug else ""
        links.append(f'<a href="{doc["html_file"]}"{cls}>{html.escape(doc["short_nav"])}</a>')
    return "\n          ".join(links)


def render_document_page(doc: dict) -> dict[str, int]:
    doc_rev = doc.get("revision", REVISION)
    doc_status = doc.get("status", DOC_STATUS)
    md_path = DOCS_DIR / doc["md_file"]
    md_text = md_path.read_text(encoding="utf-8")
    body_md = apply_strikethrough(strip_cover_header(md_text))

    md_parser = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )
    raw_html = md_parser.convert(body_md)
    body_html, toc_entries, stats = enhance_html(raw_html)

    # Sidebar TOC HTML
    sidebar_toc_items = [
        f'<li><a class="toc-level-{lvl}" href="#{hid}">{html.escape(title)}</a></li>'
        for lvl, hid, title in toc_entries
    ]
    sidebar_toc_html = "\n          ".join(sidebar_toc_items)

    # Print TOC HTML (H2 & H3 for clean compact PDF overview)
    print_toc_items = [
        f'<li class="toc-p-{lvl}"><a href="#{hid}">{html.escape(title)}</a></li>'
        for lvl, hid, title in toc_entries
        if lvl in (2, 3)
    ]
    print_toc_html = "\n          ".join(print_toc_items)

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(doc["title"])} — Rev {doc_rev} | MARS Research</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/style.css?v={ASSET_VER}" />
  <style>
    @page {{
      size: A4 portrait;
      margin: 22mm 18mm 20mm 18mm;
      @top-left {{
        content: "{doc['code']} — {doc['title']}";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        font-weight: 600;
        color: #475569;
        border-bottom: 0.5pt solid #cbd5e1;
        padding-bottom: 2.5mm;
        margin-bottom: 4mm;
        vertical-align: bottom;
      }}
      @top-right {{
        content: "Rev {doc_rev} · MARS Research";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        color: #64748b;
        border-bottom: 0.5pt solid #cbd5e1;
        padding-bottom: 2.5mm;
        margin-bottom: 4mm;
        vertical-align: bottom;
        white-space: nowrap;
      }}
      @bottom-left {{
        content: "BRAIN Robotics Laboratory, IST, VISTEC";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        color: #64748b;
        border-top: 0.5pt solid #cbd5e1;
        padding-top: 2.5mm;
        margin-top: 3mm;
        vertical-align: top;
      }}
      @bottom-right {{
        content: counter(page) "/" counter(pages);
        font-family: "JetBrains Mono", "Inter", monospace;
        font-size: 8pt;
        font-weight: 600;
        color: #334155;
        border-top: 0.5pt solid #cbd5e1;
        padding-top: 2.5mm;
        margin-top: 3mm;
        vertical-align: top;
      }}
    }}
    @page :first {{
      margin: 20mm 18mm 20mm 18mm;
      @top-left {{ content: none; border: none; }}
      @top-right {{ content: none; border: none; }}
      @bottom-left {{ content: none; border: none; }}
      @bottom-right {{ content: none; border: none; }}
    }}
  </style>
</head>
<body>
  <header class="topbar no-print">
    <div class="topbar-left">
      <button id="toc-toggle" class="btn btn-icon toc-toggle" type="button" aria-label="Toggle table of contents">☰</button>
      <a class="brand" href="index.html">
        <span class="brand-mark">MARS</span>
        <span>Docs Suite</span>
      </a>
      <nav class="doc-nav" aria-label="Documents">
          {build_nav_links(doc["slug"])}
      </nav>
    </div>
    <div class="topbar-right">
      <div class="search-box">
        <span class="search-icon">⌕</span>
        <input id="doc-search" type="search" placeholder="Search ID or keyword..." aria-label="Search document" />
        <span id="search-count" class="search-count"></span>
      </div>
      <a class="btn" href="docs/{doc["md_file"]}" target="_blank" rel="noopener" title="View source Markdown">.md</a>
      <button id="theme-toggle" class="btn" type="button">☾ Dark</button>
      <button id="print-pdf-btn" class="btn" type="button" title="Print directly from browser">🖨 Print</button>
      <a class="btn btn-primary" href="{doc["pdf_file"]}" target="_blank" rel="noopener" title="Open/Download verified A4 PDF with 20mm margins">⬇ Download PDF</a>
    </div>
  </header>

  <div class="doc-layout">
    <aside id="sidebar" class="sidebar no-print" aria-label="Table of Contents">
      <p class="sidebar-title">Contents</p>
      <ul class="toc-list">
          {sidebar_toc_html}
      </ul>
    </aside>

    <main class="doc-main">
      <article class="doc-paper">
        <header class="doc-cover">
          <div class="doc-cover-eyebrow">
            <span class="doc-code">{html.escape(doc["code"])}</span>
            <span class="rev-pill">Revision {doc_rev} · {doc_status}</span>
          </div>
          <h1>{html.escape(doc["title"])}</h1>
          <p class="doc-cover-subtitle">{html.escape(SYSTEM_NAME)}</p>
          <div class="meta-grid">
            <div class="meta-item">
              <span class="meta-label">Organization</span>
              <span class="meta-value">{html.escape(ORGANIZATION)}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Document Revision</span>
              <span class="meta-value">Revision {doc_rev} ({doc_status})</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Updated</span>
              <span class="meta-value">{UPDATED_DATE}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Source File</span>
              <span class="meta-value">docs/{html.escape(doc["md_file"])}</span>
            </div>
          </div>
        </header>

        <nav class="print-toc" aria-label="Print Table of Contents">
          <h2>Table of Contents</h2>
          <ul>
          {print_toc_html}
          </ul>
        </nav>

        <div id="doc-content" class="doc-content">
{body_html}
        </div>
      </article>
    </main>
  </div>

  <button id="back-to-top" class="back-to-top no-print" type="button" aria-label="Back to top">↑</button>
  <script src="assets/doc-viewer.js?v={ASSET_VER}"></script>
</body>
</html>
"""

    out_path = ROOT / doc["html_file"]
    out_path.write_text(page_html, encoding="utf-8")
    return stats


def render_index_page(all_stats: dict[str, dict[str, int]]) -> None:
    cards = []
    for doc in DOCUMENTS:
        st = all_stats[doc["slug"]]
        chips = "".join(
            f'<span class="stat-chip">{html.escape(h)}</span>' for h in doc["highlights"]
        )
        chips += (
            f'<span class="stat-chip">{st["sections"]} sections</span>'
            f'<span class="stat-chip">{st["tables"]} tables</span>'
        )
        cards.append(
            f"""      <article class="doc-card">
        <div>
          <div class="doc-card-top">
            <span class="doc-code">{html.escape(doc["code"])}</span>
            <span class="rev-pill">Rev {doc.get("revision", REVISION)}</span>
          </div>
          <h2>{html.escape(doc["title"])}</h2>
          <p>{html.escape(doc["summary"])}</p>
          <div class="doc-stats">{chips}</div>
        </div>
        <div class="doc-actions">
          <a class="btn btn-primary" href="{doc["html_file"]}">Open Web View</a>
          <a class="btn" href="{doc["pdf_file"]}" target="_blank" rel="noopener">⬇ Download PDF</a>
          <a class="btn" href="docs/{doc["md_file"]}" target="_blank" rel="noopener">Raw .md</a>
        </div>
      </article>"""
        )

    cards_html = "\n".join(cards)

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(SYSTEM_NAME)} — Documentation Suite (Rev {REVISION})</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/style.css?v={ASSET_VER}" />
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="brand" href="index.html">
        <span class="brand-mark">MARS</span>
        <span>Documentation Portal</span>
      </a>
      <nav class="doc-nav" aria-label="Documents">
          {build_nav_links(None)}
      </nav>
    </div>
    <div class="topbar-right">
      <button id="theme-toggle" class="btn" type="button">☾ Dark</button>
    </div>
  </header>

  <main class="portal-wrap">
    <section class="hero">
      <div class="hero-badges">
        <span class="hero-badge">REVISION {REVISION}</span>
        <span class="hero-badge">ISO/IEC/IEEE 29148, 15288 &amp; 42010:2022</span>
        <span class="hero-badge">BRAIN ROBOTICS LAB · IST · VISTEC</span>
      </div>
      <h1>{html.escape(SYSTEM_NAME)}</h1>
      <p>
        Unified Systems Engineering documentation suite covering Business Analysis,
        Stakeholder Needs &amp; Requirements (StRS), System Requirements Specification (SyRS),
        System Architecture Description (SAD, ISO/IEC/IEEE 42010:2022), and Architecture Decision
        Records (ADR). Every document is searchable online and formatted for publication-grade A4 PDF export.
      </p>
    </section>

    <section class="kpi-strip" aria-label="Critical Performance Targets">
      <div class="kpi-card">
        <div class="kpi-val">≥ 10 units</div>
        <div class="kpi-lbl">Simultaneous Fleet (CPP-01)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≥ 0.5 m/s</div>
        <div class="kpi-lbl">Max Linear Velocity (CPP-02)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≤ 10 cm</div>
        <div class="kpi-lbl">Waypoint Accuracy (CPP-03)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≥ 30 min</div>
        <div class="kpi-lbl">Continuous Endurance (CPP-04)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≤ 120 s</div>
        <div class="kpi-lbl">Battery Swap Time (CPP-05)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≥ 10 Hz</div>
        <div class="kpi-lbl">Telemetry Sampling (CPP-06)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≤ 100k THB</div>
        <div class="kpi-lbl">Initial System Budget (SYS-C-001)</div>
      </div>
    </section>

    <h2 class="section-heading">Engineering Documents (Revision {REVISION})</h2>
    <section class="doc-grid">
{cards_html}
    </section>

    <section class="trace-card">
      <h2 class="section-heading" style="margin-bottom: 0.35rem;">End-to-End Traceability Chain</h2>
      <p style="margin: 0; font-size: 0.86rem; color: var(--text-muted);">
        All three documents follow the ISO/IEC/IEEE 15288 &amp; 29148 requirements engineering progression:
      </p>
      <div class="trace-flow">
        <span class="trace-node">BO &amp; FC (Business Analysis)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">SN &amp; DSN (Stakeholder Needs)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">STR &amp; CPM (Stakeholder Req.)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">SF &amp; SYS (System Req.)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">SE (System Elements)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">AE, IIF &amp; ADR (Architecture)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">VC &amp; CPP (Verification)</span>
      </div>
    </section>

    <footer class="portal-footer">
      <strong>{html.escape(ORGANIZATION)}</strong> · Revision {REVISION} ({DOC_STATUS}) · Updated {UPDATED_DATE}<br />
      Click <strong>Download PDF</strong> on any document to open a pre-rendered, print-ready A4 PDF with 20 mm / 18 mm margins and full table borders.
    </footer>
  </main>

  <script src="assets/doc-viewer.js?v={ASSET_VER}"></script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")


def find_chromium_binary() -> str | None:
    """Locate a Chromium-based browser for headless A4 PDF rendering."""
    candidates = [
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "msedge",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
        if Path(candidate).is_file():
            return candidate
    return None


def build_pdfs() -> None:
    """Render all 3 HTML documents into print-ready A4 PDFs under pdf/."""
    browser = find_chromium_binary()
    if not browser:
        print("Warning: No Chrome/Edge binary found; skipping PDF generation.")
        return

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for doc in DOCUMENTS:
        html_path = (ROOT / doc["html_file"]).resolve()
        pdf_path = (ROOT / doc["pdf_file"]).resolve()
        file_url = "file:///" + quote(html_path.as_posix().lstrip("/"), safe="/:")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            file_url,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if pdf_path.exists() and pdf_path.stat().st_size > 0:
            print(f"Built {doc['pdf_file']} ({pdf_path.stat().st_size:,} bytes)")
        else:
            print(f"Failed to build {doc['pdf_file']}: {result.stderr.strip()}")


def main() -> None:
    all_stats: dict[str, dict[str, int]] = {}
    for doc in DOCUMENTS:
        stats = render_document_page(doc)
        all_stats[doc["slug"]] = stats
        print(f"Built {doc['html_file']} ({stats['sections']} sections, {stats['tables']} tables)")

    render_index_page(all_stats)
    print("Built index.html")

    # Ensure .nojekyll exists for GitHub Pages
    nojekyll = ROOT / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_text("", encoding="utf-8")
        print("Created .nojekyll")

    build_pdfs()


if __name__ == "__main__":
    main()

