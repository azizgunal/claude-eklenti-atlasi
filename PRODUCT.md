# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- Turkish- and English-speaking Claude Code users who want to extend Claude with plugins, skill packs, MCP servers and helper tools.
- Two levels share one surface: beginners who do not yet know what a skill, MCP server or hook is and need plain explanations and safe defaults; developers who want to filter by component type, data access, requirements and compatibility and read install details quickly.
- Typical job: "I want Claude to do X; show me the trustworthy, popular tools for X, let me pick a few, and give me the exact instructions to install them."

## Product Purpose

Claude Eklenti Atlası (Claude Plugin Atlas) at ai.codesla.com lists the Claude Code ecosystem in one browsable catalog: Anthropic's public plugin directory, the official Claude Code marketplace entries, and curated projects outside the directory. Items are ranked by GitHub stars and official install counts, and many carry Turkish descriptions and usage notes. Visitors select items, then use "Claude'a ver" (Give to Claude) to get a ready prompt, terminal commands, slash commands or a share link that installs the selection in their own Claude.

Success: a visitor finds a fitting tool in under a minute, understands what it does and what it needs (keys, Node, Docker, data leaving the machine), and leaves with working install instructions.

## Positioning

The only bilingual (Turkish/English) atlas that merges Anthropic's directory, official install statistics and GitHub stars in one place, adds human-written Turkish explanations and warnings, and turns a selection into copy-paste instructions for Claude itself rather than a list of links.

## Operating Context

- Visitors usually arrive with Claude Code open in another window and paste the generated instructions there.
- Data is refreshed manually by the owner (`./guncelle.sh`); the site says it is "regularly updated", never daily.
- Sources: Anthropic directory API (components, data-access types, taxonomy, compatibility, license, icons, verification tier), the official Claude Code install-count JSON, GitHub GraphQL (stars, archive state, last push).

## Capabilities and Constraints

- Static site on GitHub Pages: one `site/index.html` (CSS, bilingual strings `T.tr` / `T.en`, app code) plus generated `site/veri.json`. No server, no build step, no framework.
- Collector `toplayici/topla.py` uses only the Python standard library. Hand-written curation lives in `toplayici/kurasyon.json`.
- About 4,000 items; the data file must stay small enough to load quickly on mobile.
- Existing behaviour that must survive: selection persisted in localStorage, share links (`#s=<ids>`), language switch (`?lang=`), the "Claude'a ver" sheet with prompt / terminal / slash / share outputs.
- Public repository: no secrets in code or data.

## Brand Commitments

- Name: Claude Eklenti Atlası / Claude Plugin Atlas, published by Codesla (ai.codesla.com). Not affiliated with Anthropic; the site must say so.
- Voice: plain, practical, honest about risks (data leaving the machine, API keys, archived projects).

## Evidence on Hand

- Real catalog data in `site/veri.json` (directory, official and external items with stars, installs, components, requirements, Turkish notes).
- No testimonials, user counts or press exist; do not invent them.

## Product Principles

1. Trust first: show who verified an item, what data it touches and what it requires before asking anyone to install it.
2. One surface, two depths: beginners get sensible defaults and explanations; developers get every facet one click away.
3. Instructions over links: the end product is something the visitor pastes into Claude.
4. Bilingual parity: every visible string exists in Turkish and English.
5. Honest freshness: show the data date and sources; never overstate update frequency.

## Accessibility & Inclusion

- Keyboard-operable filters, cards and dialogs; visible focus; screen-reader labels in both languages.
- Light and dark themes following the system setting; respects reduced motion.
- Works on mobile, where filters move into a drawer.
