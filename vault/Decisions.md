---
type: log
title: Decisions
updated: 2027-01-02
tags: [positron, decisions]
---

# Decisions

Newest first. One entry per styling or process call, with the reason.

## 2027-01-02: Simpler menu, and the painter is now the Configurator

- **"Our Projects" in the nav is one plain button.** The dropdown is gone. `printers.html` and the footer list the projects.
- **Documentation is out of the top nav.** The page stays, linked from the homepage and the footer, and each printer has its own Documentation button.
- **The color painter is called "Positron Configurator"** and has its own section on the Positron page, in place of the small "Try Your Colors" link. "Positron" stays in the page title so it isn't mixed up with the Prusawire Configurator. The address is still `painter.html`, so shared color links keep working.

## 2027-01-01: Color painter page

- **`painter.html` ("Paint Your Positron")** shows the Positron v3.2 in 3D with a Primary and an Accent picker, 12 color ideas, and tap-a-part to paint just that part. It's linked from the Our Projects menu, the footer, and "Print Your Own" on the Positron page.
- **Solid colors only.** Multi-color patterns were tried and dropped, so every scheme can be printed with the release STLs.
- **Parts follow the STL file names:** Primary, Accent or [a]. Parts marked "Any" follow Primary. The lip spool holder mod in the CAD is treated as Accent.
- **Model:** `assets/models/positron-v3-2.json` (about 2 MB) is a simplified mesh made from `PositronV3.2.2_2026-01-26.step`, with hidden hardware removed. It's for display only, and has to be made again when the CAD changes.
- **Share links** keep the scheme in the address after the `#`, so there's no server or tracking.
- **`--stage`** is a new grey token for the 3D view, because black parts disappear on the site background.

## 2026-12-31: Site cleanup

- **Gluon Extruder page added** (`gluon.html`): specs, flow tests and build cost from the team's own numbers and photos. Georgijs is credited for the design and testing, and the files link goes to the Slimstruder toolhead on Printables. Our Projects is now a 2 x 2 grid. New `.table` style for data tables.
- **"Our Printers" is now "Our Projects"** in the nav, page, homepage and footer. The address stays `printers.html`, so old links work.
- **Documentation is split by printer.** The Documentation page has separate Positron and Prusawire sections, and those two cards on Our Projects get a Documentation button (`.btn-row`), so nobody mixes up the two sets of docs. Proton gets none because it has none.
- **Proton is a tech demo.** It isn't going into production, so the "beta in 2026" status is gone. The October 8 blog post has a dated update saying so.
- **Credits:** shorter thank-yous in card grids, plus the shared partner grid. The unused `.thanks-block` style is removed.
- **Printables** is linked from the footer and the Documentation page.
- **Gallery photos over 2200 px were resized**, and two PNG photos became JPEGs, to speed up the page. No other edits.
- **`positron.html` is the store page.** Kits come first, then parts, then the pitch. Each store is a full-width `.store` button (replaces `.retailer`). On Our Projects, Positron's button is Buy and Prusawire's is Get Parts (its parts list). Proton keeps Details because it isn't for sale.
- **3DJake and DMS removed** from the retailers. 3DJake's page says the shop no longer sells the kit, and the DMS kit page is a 404.
- **The Gluon page says it's a beta**, because its Printables listing says the files are incomplete and there's no build guide.
- **The affiliate note sits under the kit list and the parts list**, so each * is explained where it's used.
- **Versions use a lowercase v** (Positron v3.2), because the v means version. Brand Manual 1.2 says the same.
- **Old sponsor files stay in the repo** (e.g. `partner-eibos.webp`), in case a sponsor comes back.

## 2026-11-05: 3DPrintTopia photo under the partner grid

- The team's own photo of two Positrons at 3DPrintTopia, with partner plates in front, sits at full container width below the partner cards on the homepage. It shows the partners alongside the hardware at an event, which the brand manual asks photography to show (portability, events).
- No caption, alt text only. It's the team's photo, so no `via @handle` credit applies (BRAND_MANUAL §7.4 covers community photos).
- Styled by a reusable `.section-photo` class (card radius, `--shadow`, 46px top margin to match the section intro's spacing) rather than inline styles.
- The image was resized to 2000×1333 and saved as a quality-60 JPEG (346 KB). No other edits.

## 2026-10-03: Numakers back as a partner

- Numakers was removed on 2026-10-02 and re-added a day later with its Positron link, `https://numakers.com/Positron3d`. The card, logo and chip are unchanged from before.

## 2026-10-02: Build the site at deploy time; new posts aren't drafts by default

- **What broke:** uploaded posts weren't appearing. Investigation found three causes:
  1. while the repo was briefly private, branch protection was off (free plan), so uploads went straight to `main` with no PR;
  2. the Build site workflow only runs on PRs, so no pages were generated;
  3. every test post had `draft: true`, because the editor ticked Draft by default;
  4. a re-downloaded file arrived as `name (1).md`, which failed the file-name check.
- **Fixes:**
  - Cloudflare's deploy now runs `build.py --lenient`, so any post on `main` publishes and a broken one is skipped, not fatal;
  - the editor starts posts unticked, and saving a draft says it won't publish;
  - the build log names every skipped draft;
  - the build ignores a browser's ` (1)` download suffix;
  - the unused GitHub Pages workflow is removed (Cloudflare serves the domain).

## 2026-10-01: Alignment rules from a measured audit

- **`.btn { line-height: inherit }`:** `<button>` elements don't inherit line height, so `<button class="btn">` was 33 px while `<a class="btn">` was 41 px. All buttons now match.
- **`.split > * { min-width: 0 }`, and images inside grids never get a fixed `max-width` larger than their column:** at 360 px the homepage award image (`max-width:340px`) grew its grid column past the screen.
- **Editor controls share heights per row** (toolbar buttons, mode switch and dropdowns at 34 px; form fields at 44 px), and rows centre their items.
- **Toolbar dividers are layout-neutral marks**, hidden at the start of each wrapped row. Hiding them by changing padding made the row re-wrap, then flip back, in a loop.
- **Why:** checked by measuring every row, edge, height and overflow at 1440, 1280, 1024, 900, 768, 560, 412 and 360 px, not by eye.

## 2026-10-01: Blog built from a `Blog/` folder

- Posts are Markdown files in `Blog/`, rendered at build time by `assets/py/blogmd.py` (Python-Markdown and pymdown-extensions, the site's first Python dependencies). The drafting app runs the same file in the browser through Pyodide.
- A PR workflow rebuilds the pages, because `main` is protected and most authors will upload through GitHub's web UI.
- **Why:** the team asked for a blog with full formatting (text wrap around images and more) that people can write without touching the site code. One renderer means the editor preview can't drift from the published page.

## 2026-09-29: Roles, the brand owner and approvers

- **@nomadsgalaxy (TheNomad) is the brand owner.** **@erikbuild** (Erik Reynolds) and **@smiksky** (Scott Mikutsky) are approvers, and any of the three can approve website PRs.
- Brand rules live in the private `Positron3D/Positron-Brand` repo (brand manual, design system, tokens, logos). Brand-defining changes there need the brand owner.

## 2026-09-29: PR-only workflow with maintainer approval

- `main` is protected. Changes arrive by PR and need an approving code-owner review from **@nomadsgalaxy**, **@erikbuild** or **@smiksky** (`.github/CODEOWNERS`). @nomadsgalaxy (TheNomad) is also the brand owner.
- Every PR must be checked locally first with `_build/preview.py` screenshots at desktop, phone and wide widths.
- **Why:** visual regressions and `build.py`/HTML drift were reaching the live site directly from `main`.

## 2026-09-29: Agent guide and in-repo vault

- `AGENTS.md` (imported by `CLAUDE.md`) is the shared rulebook for every agent and contributor. This vault is the shared context.
- **Why:** so anyone using agents on the repo follows the same rules.

## 2026-09-29: Prusa chip is the white logo on Prusa Orange

- Official white Prusa Research logo on `#fd5000`.
- **Why:** black on orange was requested first, but the Prusa Brand Manual 1.0 only shows the **white** logo on full Prusa Orange. White was chosen to match the manual. See [[Brand/Prusa]].

## 2026-09-29: Chips take each logo's background colour

- LDO `#35669a`, SendCutSend `#cc2127`, EIBOS `#fff`. LDO was trimmed to its wordmark and SendCutSend cropped to its raygun, each with reduced chip padding.
- **Why:** logos with their own solid backgrounds looked like small boxes floating inside the dark chip. See [[Partner Logo Chips]].

## 2026-09-29: Numakers logo recoloured for the dark chip

- The supplied wordmark had black text on a transparent background, which was invisible on `#1e232b`. The text was recoloured white and the yellow hexagon kept.

## 2026-09-29: `build.py` re-synced with `index.html`

- The partners section in `build.py` was brought back in line with `index.html` after the May drift. See [[Build System]].
