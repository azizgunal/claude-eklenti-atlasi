---
name: Claude Eklenti Atlası
description: Dense bilingual working catalog of Claude Code plugins, skills and MCP servers; every item answers the same four setup questions.
colors:
  shell: "#1d4a35"
  shell-raised: "#245a41"
  shell-ink: "#f0f6f1"
  shell-ink-muted: "#bcd3c3"
  shell-line: "#2f644a"
  sage-ground: "#f3f6f0"
  rail-sage: "#ecf0e8"
  panel: "#ffffff"
  sunk: "#f6f8f4"
  ink: "#152019"
  ink-secondary: "#46534a"
  ink-muted: "#5f6b63"
  rule: "#dbe2d7"
  rule-strong: "#c4cdbf"
  tomato: "#c13e27"
  tomato-deep: "#a8331f"
  tomato-ink: "#ffffff"
  tomato-soft: "#fbe5df"
  marigold: "#d99a0b"
  marigold-soft: "#fdf4dc"
  leaf: "#24713f"
  leaf-soft: "#e1f0e5"
  amber-ink: "#7f5600"
  amber-soft: "#faefcf"
  sky: "#1f5c9e"
  sky-soft: "#e1ecf8"
  plum: "#723a87"
  plum-soft: "#f1e5f5"
  brick: "#a8352a"
  brick-soft: "#f8e1dd"
  slate: "#3f5160"
  slate-soft: "#e4eaef"
typography:
  display:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "27px"
    fontWeight: 750
    lineHeight: 1.1
    letterSpacing: "-0.005em"
    fontVariation: "'wdth' 80"
  headline:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 750
    lineHeight: 1.15
    fontVariation: "'wdth' 82"
  title:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.2
    fontVariation: "'wdth' 84"
  body:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
    fontVariation: "'wdth' 100"
  body-card:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.5
    fontVariation: "'wdth' 100"
  label:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "11.5px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.07em"
    fontVariation: "'wdth' 85"
  strip-key:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "10px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "0.07em"
    fontVariation: "'wdth' 85"
  strip-value:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "12.5px"
    fontWeight: 600
    lineHeight: 1.25
    fontVariation: "'wdth' 90"
  badge:
    fontFamily: "Archivo, -apple-system, BlinkMacSystemFont, Segoe UI, system-ui, sans-serif"
    fontSize: "10.5px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.05em"
    fontVariation: "'wdth' 88"
  mono:
    fontFamily: "ui-monospace, SF Mono, Menlo, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.4
rounded:
  hairline: "2px"
  xs: "4px"
  sm: "5px"
  md: "8px"
  lg: "10px"
  xl: "12px"
  sheet: "14px"
  pill: "999px"
spacing:
  "1": "4px"
  "2": "6px"
  "3": "8px"
  "4": "10px"
  "5": "12px"
  "6": "14px"
  "7": "16px"
  "8": "20px"
  "9": "26px"
components:
  button-primary:
    backgroundColor: "{colors.tomato}"
    textColor: "{colors.tomato-ink}"
    rounded: "{rounded.md}"
    padding: "0 13px"
    height: "34px"
  button-primary-hover:
    backgroundColor: "{colors.tomato-deep}"
  button-secondary:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0 13px"
    height: "34px"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink-secondary}"
    rounded: "{rounded.md}"
    padding: "0 13px"
  button-ghost-hover:
    backgroundColor: "{colors.sunk}"
    textColor: "{colors.ink}"
  shell-button:
    backgroundColor: "transparent"
    textColor: "{colors.shell-ink}"
    rounded: "{rounded.md}"
    padding: "0 11px"
    height: "34px"
  shell-button-hover:
    backgroundColor: "{colors.shell-raised}"
  search-input:
    backgroundColor: "{colors.shell-raised}"
    textColor: "{colors.shell-ink}"
    rounded: "9px"
    padding: "0 44px 0 38px"
    height: "38px"
  search-input-focus:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
  card:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "14px 14px 12px"
  setup-strip-cell:
    backgroundColor: "{colors.sunk}"
    textColor: "{colors.ink}"
    typography: "{typography.strip-value}"
    padding: "6px 8px 7px"
  badge:
    backgroundColor: "{colors.sunk}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.badge}"
    rounded: "{rounded.sm}"
    padding: "4px 6px"
  badge-anthropic:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
  chip:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "4px 6px 4px 10px"
    height: "30px"
  quick-toggle-on:
    backgroundColor: "{colors.leaf-soft}"
    textColor: "{colors.leaf}"
    rounded: "{rounded.pill}"
    padding: "5px 10px"
  rail-view-current:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "7px 8px"
    height: "36px"
  selection-dock:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
    rounded: "{rounded.xl}"
    padding: "8px 8px 8px 16px"
    width: "min(760px, calc(100vw - 24px))"
  drawer:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    width: "min(580px, 100vw)"
---

# Design System: Claude Eklenti Atlası

## Overview

**Creative North Star: "The Seed Packet Rack"**

A working catalog, not a showroom. Every item is a packet on a rack: a name, a short honest description, and on the back the same printed growing-conditions block in the same place on every packet. Here that block is the setup strip, four cells that answer what is inside, where the data goes, what must be installed, and where it runs. The visitor scans the rack by comparing those blocks across rows, so their sameness is the design.

The world is flat colour on a faint sage ground. A deep leaf-green shell (top bar and selection dock) frames white cards drawn with 1px rules; there are no shadows, no gradients as decoration, no imagery beyond plugin icons fetched at runtime. Colour carries meaning, never mood: tomato red is the act-and-select colour, marigold frames what is selected and flags extra installs, sky blue means data leaves the machine, plum means it runs locally, leaf green means it stays inside or runs here. Density is high and deliberate (three cards per row at desktop, 13px card prose, tabular figures everywhere) and rank is made with width, weight, case and rules rather than size jumps.

One variable family, Archivo, does all the talking: condensed widths (78–90%) for headings, labels, badges and strip cells; normal width for reading prose. The old cream-and-serif look (Iowan Old Style headings, terracotta accent) is the confirmed anti-reference this world replaced.

**Key Characteristics:**
- Leaf-green shell bar and dock framing a sage ground with flat white cards.
- The 2×2 setup strip (İçerik / Veri / Kurulum / Çalışır) on every card, in the same position, with semantic colour per cell.
- Semantic colour only: each hue maps to one meaning across badges, strip cells, list tags and component access labels.
- Single variable family, width as the hierarchy axis; tabular numerals for every count.
- Full light and dark themes from one token set; dark follows the system unless the visitor picks a theme.

## Colors

A flat, semantic palette: a green frame, a near-white working surface, and five meaning-bearing hues that never decorate.

### Primary
- **Leaf Shell** (#1d4a35): the top bar, the selection dock, the Anthropic-reviewed badge and the browser `theme-color`. It is the frame of the instrument, not an accent; it never appears as a button fill inside the main area.
- **Shell Raised** (#245a41): hover fill for shell buttons, the resting search field, the wordmark tile.
- **Shell Ink / Shell Ink Muted / Shell Line** (#f0f6f1 / #bcd3c3 / #2f644a): text, secondary text and 1px borders on the shell.

### Secondary
- **Tomato** (#c13e27, hover Tomato Deep #a8331f, Tomato Soft #fbe5df): the one action colour. "Claude'a ver", the "Seçimim" count button, the card checkbox when ticked, and its hover border. If it is red, clicking it acts on the selection.
- **Marigold** (#d99a0b, Marigold Soft #fdf4dc): the selected-card frame (1px border plus 1px ring), selected list rows, text selection, and the "Öne çıkan" badge background.

### Tertiary (semantic status hues)
- **Leaf** (#24713f, soft #e1f0e5): data stays inside Claude, no extra install, official marketplace, active toggles and facet counts, the zone boxes where a component runs.
- **Sky** (#1f5c9e, soft #e1ecf8): data leaves to an outside service; also links and the focus ring.
- **Plum** (#723a87, soft #f1e5f5): local execution on the visitor's computer; the "new" badge.
- **Amber Ink** (#7f5600, soft #faefcf): extra install required, warning lines.
- **Brick** (#a8352a, soft #f8e1dd): archived, does-not-run, chip removal hover.
- **Slate** (#3f5160, soft #e4eaef): neutral fallback avatar tint.

### Neutral
- **Sage Ground** (#f3f6f0): page background.
- **Rail Sage** (#ecf0e8): the left facet rail and the mobile drawer footer.
- **Panel** (#ffffff): cards, drawer, sheet, inputs, current rail view.
- **Sunk** (#f6f8f4): strip cells, table header, command rows, code blocks, drawer footer.
- **Ink / Ink Secondary / Ink Muted** (#152019 / #46534a / #5f6b63): primary text, supporting text, labels and counts.
- **Rule / Rule Strong** (#dbe2d7 / #c4cdbf): 1px card and section rules; control borders and checkbox outlines.

### Dark theme
The same roles are re-tuned, not inverted: shell #0e2118, ground #101512, rail #131a15, panel #18201b, sunk #141b16, ink #e5ebe5, rules #26312a / #36443b. Hues lift for contrast (tomato #e8674e with near-black ink #1a0d09, marigold #e6b545, leaf #72c48f, sky #86b6ea, plum #cb9fdc, amber #e6c25e, brick #f0927f). Soft tints become deep tinted fills (e.g. leaf-soft #183223). The theme applies before first paint from `localStorage`, with `prefers-color-scheme` as the default.

### Named Rules
**The One Meaning Per Hue Rule.** A hue means the same thing on a badge, a strip cell, a list tag and a component access label. Sky is always "data goes out", plum always "runs locally". Never borrow a semantic hue for decoration or emphasis.

**The Red Acts Rule.** Tomato marks actions on the selection and the selection marks themselves, nothing else. Selected *state* is shown by marigold framing; the checkbox inside it is red.

**The Soft Pair Rule.** Every status hue ships as a pair: the strong colour for text and icons, its soft tint for the fill behind it. Tinted badges drop their border; neutral badges keep the 1px rule.

## Typography

**Display Font:** Archivo variable (wdth 62–125, wght 100–900), self-hosted, with the system UI stack as fallback
**Body Font:** Archivo at normal width
**Label/Mono Font:** ui-monospace stack for repository paths, commands and component names

**Character:** A grotesque that changes voice by width. Condensed and heavy, it reads as printed packet labelling; at 100% width it is plain and legible for descriptions.

### Hierarchy
- **Display** (750, 27px, 1.1, width 80%; 23px under 900px): the view title above the results ("Resmî pazar").
- **Headline** (750, 22px, 1.15, width 82%): drawer item name; the guide sheet uses 25px at the same settings; empty-state heading 19px/700.
- **Title** (700, 16px, 1.2, width 84%): card item name; 13.5px in list rows. The wordmark is 700/17px at width 78%.
- **Body** (400, 14px, 1.5, width 100%): page and drawer prose, max 70–92ch. Inside cards, descriptions drop to 13px and clamp at three lines; all card prose is one size, ranked by weight and colour.
- **Label** (700, 10–12px, uppercase, 0.06–0.07em, width 85%): rail group headings, facet titles (13.5px mixed case at width 88%), drawer section heads, table headers, strip cell keys.
- **Badge** (700, 10.5px, uppercase, 0.05em, width 88%): source and status badges.
- **Mono** (12px, 1.4): repository slug under every item name; 12.5px in command rows.

### Named Rules
**The Width Before Size Rule.** Hierarchy is built with width, weight and case. Card internals use at most two text sizes besides labels; do not introduce new size steps to rank content.

**The Tabular Count Rule.** Every number (counts, stars, installs, dates, ranks) uses tabular figures so columns of numbers align across cards and rows.

## Layout

A fixed app frame, max 1600px wide. A 56px sticky shell bar holds the wordmark (244px column), a search field up to 720px, data date, info, TR/EN, theme and "Seçimim". Below it, a two-column grid: a 264px sticky facet rail (own scroll, `--rail` ground, 1px right rule) and the main column (padding 20px 26px, 150px bottom room for the dock).

Results render as an auto-fill grid of cards, minimum 318px, 12px gap, which gives three columns at common desktop widths. A list view shows the same data as a full-density table with a sticky header under the shell. The selection dock floats centred 16px above the bottom edge, max 760px.

Spacing uses small, tight steps (4, 6, 8, 10, 12, 14, 16, 20, 26px); card internals stack at 10px, controls sit 6–10px apart.

Responsive: at 1180px the date hides and the brand column shrinks. At 900px the shell wraps with search on its own row, the rail becomes a left drawer (min(340px, 92vw)) with a sticky footer of actions, the grid goes single-column, the card/list toggle hides, and every interactive control grows to a 40px minimum target.

## Elevation & Depth

Flat by construction. Depth comes from tonal layering (sage ground, white panel, sunk cells) and 1px rules, never from shadows. The only `box-shadow` in the system is a 1px marigold ring that doubles the selected card's border; it is a stroke, not elevation. Overlays (drawer, sheet, mobile rail) separate from the page with a scrim (rgba(14,26,19,.42) light, rgba(0,0,0,.6) dark) and a 1px border.

### Named Rules
**The Rule Not Shadow Rule.** Separation is a 1px line in Rule or Rule Strong. If something needs to stand out, it changes border colour or fill, it does not lift.

## Shapes

Gently rounded rectangles in a short scale: 2px for the zone boxes, 4–5px for small tags, badges, checkboxes and the shortcut key, 8px for every control and the setup strip, 10px for cards, the intro panel and the list table, 12px for the dock and empty state, 14px for the modal sheet. Pills (999px) are reserved for filter chips, quick toggles, facet count bubbles and output tabs. The setup strip's 2×2 cells are separated by 1px gaps over a rule-coloured ground, so the grid lines are made by the background showing through, not by borders.

## Components

### Buttons
Compact and firm; weight 650, 13px, 34px tall.
- **Shape:** gently rounded (8px).
- **Primary:** Tomato fill, white text, Tomato Deep on hover. Used for "Claude'a ver" and the shell "Seçimim" button (which carries a translucent dark count pill).
- **Secondary:** white panel, 1px Rule Strong border; hover darkens the border to Ink Muted.
- **Ghost:** transparent, Ink Secondary text; hover fills Sunk.
- **Shell buttons:** transparent with Shell Line border on the green bar, Shell Raised on hover. On the dock, secondary buttons adopt the same shell treatment.
- **Sizes:** sm is 30px / 12.5px; icon buttons are square. Under 900px all grow to 40px.
- **Focus:** 2px Sky outline, 2px offset; on the shell and dock the outline switches to Shell Ink.

### Chips
- **Active filter chips:** white pill, 1px Rule Strong border, 12.5px/600 with the facet name muted; hovering turns border and the × icon Brick. "Clear all" is the same pill with a dashed border.
- **Quick toggles (rail):** white pill; pressed state is Leaf Soft fill, Leaf border and text, with a check icon revealed.
- **Badges:** small uppercase condensed tags, 5px radius. Neutral badges are Sunk with a 1px rule; source badges are tinted by meaning (Anthropic review on Leaf Shell, partner on Sky Soft, official marketplace on Leaf Soft, featured on Marigold Soft with Amber text, new on Plum Soft, archived on Brick Soft). Each badge is tied to a data field from the collector, never decorative.

### Cards / Containers
- **Corner Style:** 10px.
- **Background:** Panel on Sage Ground.
- **Shadow Strategy:** none (see Elevation).
- **Border:** 1px Rule, Rule Strong on hover; selected is Marigold border plus 1px Marigold ring, and the strip border warms toward Marigold.
- **Internal Padding:** 14px 14px 12px, 10px vertical gap.
- **Order:** checkbox, 36px icon/avatar tile (8px radius; tinted initial when there is no icon), condensed name, mono repo slug and rank on the right; badges; three-line description; "Ne zaman işe yarar" line; optional amber warning line; setup strip pinned to the bottom; footer of stars, installs, date and actions.

### Inputs / Fields
- **Search:** sits on the shell as a Shell Raised field with Shell Line border and a "/" key hint; on focus it turns into a white field with ink text and the hint hides.
- **Rail facet search and selects:** 32–34px, white, 1px Rule Strong, 7–8px radius; selects draw their caret with two hard-stop gradient triangles.
- **Checkboxes:** facet options use native boxes tinted Leaf; card picks are custom 20px boxes, 5px radius, Rule Strong outline, Tomato fill when checked.

### Navigation
- **Shell bar:** wordmark tile and condensed title left, search centre, controls right. TR/EN is a segmented control; the pressed half inverts to Shell Ink on Leaf Shell.
- **Rail views:** full-width rows, 36px, icon, label and tabular count. Hover fills Panel; the current view is a white row with a Rule Strong border, bold text and a Leaf icon.
- **Facets:** `details` sections divided by 1px rules, condensed 13.5px titles with a rotating chevron and a Leaf count bubble when active; advanced facets sit behind a dashed full-width button.
- **Mobile:** the rail slides in from the left over a scrim with a sticky footer (apply / clear).

### Setup Strip (signature)
The growing-conditions block of the seed packet. A 2×2 grid with 1px gaps over a Rule ground, 8px radius, pinned to the bottom of every card and enlarged (10px radius, 14px values, explanatory small text) in the drawer.
- **Cells:** İçerik (contents), Veri (data), Kurulum (install), Çalışır (runs on). Each has a 10px uppercase condensed key in Ink Muted and a 12.5px/600 condensed value with a 14px icon.
- **Value colour is the verdict:** Leaf for inside/no install, Sky for data going out, Plum for local, Amber for extra install required, Ink Muted at weight 500 for unknown.
- **Zones:** the Çalışır cell shows four 11×13px boxes labelled CC · CW · AI · MS (8.5px condensed). Filled Leaf = runs, half-filled from the bottom = partial, Rule Strong outline = does not run, dashed outline = unknown.
- The list view repeats the same four verdicts as coloured icon tags in their own columns.

### Selection Dock and Drawer
- **Dock:** a Leaf Shell bar, 12px radius, centred at the bottom; it slides up (220ms, cubic-bezier(.2,.8,.2,1)) when something is selected, showing a condensed count, the selected names, "Temizle" and the Tomato "Claude'a ver".
- **Detail drawer:** right side, min(580px, 100vw), white with 1px left rule, slides in with the same curve. Header with 44px icon and 22px condensed name; body sections under uppercase labels (big strip, zone table, commands in Sunk rows with a mono line and copy button, key-value facts, component groups); Sunk footer with actions.
- **"Claude'a ver" sheet:** centred modal, 14px radius, 900px max; pill output tabs (selected inverts to Ink), a Sunk pre block for the generated prompt.

## Do's and Don'ts

### Do:
- **Do** put the four-cell setup strip on every item, in the same position and order (İçerik, Veri, Kurulum, Çalışır), with value colour carrying the verdict.
- **Do** keep each hue to one meaning: Sky for data leaving (#1f5c9e), Plum for local (#723a87), Leaf for inside/runs (#24713f), Amber for extra install (#7f5600).
- **Do** reserve Tomato (#c13e27) for actions on the selection and the ticked checkbox; show selected state with a Marigold (#d99a0b) frame.
- **Do** separate surfaces with 1px rules (#dbe2d7 / #c4cdbf) and tonal steps; keep everything flat.
- **Do** rank text with Archivo width and weight (condensed 78–90% for headings, labels, badges, strip cells; 100% for prose) and use tabular figures for every number.
- **Do** write every new string in both Turkish and English, and define every new colour for both themes.
- **Do** keep touch targets at 40px minimum under 900px.

### Don't:
- **Don't** add drop shadows, glows or decorative gradients; the only gradient fills allowed are hard-stop ones (half-filled zone box, select caret).
- **Don't** return to the cream ground, serif headings (Iowan Old Style) or terracotta accent of the replaced design.
- **Don't** use a semantic hue for decoration, emphasis or branding.
- **Don't** add a badge that is not backed by a collected data field.
- **Don't** introduce a second typeface or new body size steps inside cards.
- **Don't** use Tomato for selected state backgrounds or for anything that does not act.
