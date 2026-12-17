# Mobile Robot Platform for Multi-Agent Robotic System Research — Documentation Suite (Rev 2.3)

**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Revision:** 2.3 (Working Draft)

This repository hosts the three synchronized Systems Engineering documents (Revision 2.3) as Markdown source files and as a GitHub Pages web documentation suite with publication-grade A4 PDF export. Previous revisions are archived under `docs/archive/` (e.g., `docs/archive/rev-2.2/`).

## Documents

| # | Document | Revision | Markdown Source | Web View (GitHub Pages) | PDF |
| --- | --- | :---: | --- | --- | --- |
| 01 | **Business Analysis Process Worksheet** | Rev 2.3 | [docs/business-analysis.md](docs/business-analysis.md) | `business-analysis.html` | [PDF](pdf/01-business-analysis-rev2.3.pdf) |
| 02 | **Stakeholder Needs and Requirements Definition Process Worksheet (StRS)** | Rev 2.3 | [docs/stakeholder-requirements.md](docs/stakeholder-requirements.md) | `stakeholder-requirements.html` | [PDF](pdf/02-stakeholder-requirements-rev2.3.pdf) |
| 03 | **System Requirements Specification (SyRS)** | Rev 2.3 | [docs/system-requirements.md](docs/system-requirements.md) | `system-requirements.html` | [PDF](pdf/03-system-requirements-rev2.3.pdf) |
| 04 | **System Architecture Description (SAD — ISO/IEC/IEEE 42010:2022)** | Rev 1.0 *(Draft)* | [docs/system-architecture.md](docs/system-architecture.md) | `system-architecture.html` | [PDF](pdf/04-system-architecture-rev1.0.pdf) |
| 05 | **Architecture Decision Records (ADR — ISO/IEC/IEEE 42010:2022 §6.10)** | Rev 1.0 *(Draft)* | [docs/architecture-decisions.md](docs/architecture-decisions.md) | `architecture-decisions.html` | [PDF](pdf/05-architecture-decisions-rev1.0.pdf) |
| 06 | **System Design Description (SDD — Base Module `PCB-01`)** | Rev 0.1 *(Draft)* | [docs/system-design.md](docs/system-design.md) | `system-design.html` | [PDF](pdf/06-system-design-rev0.1.pdf) |

## Web Portal & GitHub Pages

Once pushed to GitHub and GitHub Pages is enabled (**Settings → Pages → Source: GitHub Actions**, or **Deploy from a branch: `main` / `(root)`**), the site is published at:

`https://menginventor.github.io/-Mobile-Robot_Platform-for-MARS-Research/`

### Features
- **Interactive Navigation:** Landing portal (`index.html`), document switcher, and sticky Table of Contents with active scroll-spy.
- **Instant Search & Table Filter:** Filter requirement tables by ID (e.g., `SYS-P-022`, `STR-12`, `CPP-01`) or keyword.
- **Light / Dark Theme:** Toggleable reading theme (automatically switches to clean print-ready light theme for PDF output).
- **Render to PDF:** Click **⬇ Render PDF** on any document (or from the landing page) to generate a vector-sharp A4 PDF with formal cover block, print Table of Contents, repeating table headers across page breaks, and running page numbers.

## Updating Documents

1. Edit any of the three Markdown source files in `docs/`:
   - `docs/business-analysis.md`
   - `docs/stakeholder-requirements.md`
   - `docs/system-requirements.md`
2. Regenerate the static HTML pages locally:
   ```bash
   pip install markdown
   python scripts/build_site.py
   ```
3. Commit and push to `main`. The included GitHub Actions workflow (`.github/workflows/pages.yml`) also automatically rebuilds the HTML pages from `docs/*.md` and deploys to GitHub Pages.

