---
type: reference
title: Partners
updated: 2027-01-01
tags: [positron, partners, sponsors]
---

# Partners

The partner grid on the homepage and the Credits page (one shared `PARTNER_GRID` in `build.py`), in page order. How to add one: [`AGENTS.md` §4](../AGENTS.md). Chip styling: [[Partner Logo Chips]].

| Partner (card title) | Link | Chip | Logo file / source |
|---|---|---|---|
| LDO Motors | `https://ldomotion.com` | `#35669a` (logo's blue), padding `16px 8px` | `partner-ldo.webp`, trimmed to the wordmark |
| SendCutSend | `https://sendcutsend.com` | `#cc2127` (logo's red), padding `8px` | `partner-sendcutsend.png`, cropped to the raygun |
| Siraya Tech - Filaments and Resins | `https://siraya.tech/?sca_ref=10844692.cJs7XSw1FJ` (affiliate) | dark default | `partner-siraya.png` |
| Prusa Research | `https://www.prusa3d.com/#a_aid=nomad&a_bid=11110002` (affiliate) | Prusa Orange `#fd5000` | `partner-prusa.png`, the **official white logo** from Prusa's media kit ([[Brand/Prusa]]) |
| Numakers - Filaments | `https://numakers.com/Positron3d` (Positron link) | dark default | `partner-numakers.webp`, from the supplied 2026 wordmark with the black text recoloured white |
| KB3D - Positron Kits and Posi-Wrap | `https://kb-3d.com/store/affiliatepage/2143-kb3d-x-nomad.html?affp=22155` (affiliate) | dark default: their orange `#FAA241` wordmark is transparent and measures 7.75:1 on `#1E232B`, so it isn't recoloured | `partner-kb3d.svg`, KB3D's own site logo (`kb-3d.com/store/img/cms/KB3DLogoWEB.svg`), unmodified |

## Retailer links

KB3D is also a kit retailer on `positron.html` (and the exclusive Posi-Wrap partner), with affiliate code `affp=22155`:

- Positron v3.2 kit: `https://kb-3d.com/store/positron/1154-ldo-positron-v32-3d-printer-build-kit-1714355343710.html?affp=22155`
- Printed parts kit: `…/1147-8341-printed-parts-kit-for-positron-v32-multiple-colors-1714569690334.html?affp=22155`
- Store page: `https://kb-3d.com/store/affiliatepage/2143-kb3d-x-nomad.html?affp=22155`

## History

- 2026-05-27: Siraya Tech and EIBOS3D added, PrintedSolid removed, and the "More Details" buttons dropped from the cards.
- 2026-09-29: Numakers added. Prusa switched to its affiliate link and the official white logo on orange. LDO, SendCutSend and EIBOS chips now filled with each logo's background colour.
- 2026-09-29: KB3D added as a project partner. The partner grid became a centred flex layout, so an incomplete last row is centred (4, 2 and 2 columns on desktop, tablet and phone, with compact cards on phones). Checked at 1366, 768, 412, 360 and 1920 px.
- 2026-10-02: Numakers removed.
- 2026-10-03: Numakers re-added, linking to `https://numakers.com/Positron3d`.
- 2026-11-05: A 3DPrintTopia event photo (`3dprinttopia-sponsors.jpg`, two Positrons with partner plates) added under the partner grid, full container width with alt text and no caption (`.section-photo` in `style.css`).
- 2027-01-01: EIBOS removed. The same grid now also shows on Credits as "Our Sponsors".
