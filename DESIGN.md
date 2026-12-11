---
name: MRR Painting Services
description: A Cape Cod painting contractor presented with the precision of an engineering firm.
colors:
  signal: "#2F80ED"
  signal-deep: "#1F6AD1"
  mrr-blue: "#14519D"
  navy: "#232A69"
  ink: "#0B0F2E"
  fog: "#EEF0F2"
  fog-2: "#E3E6EA"
  paper: "#FFFFFF"
  muted: "#474E6B"
  on-dark: "#F4F6FB"
  on-dark-muted: "#B9C2DC"
  ok: "#1E7F4F"
  warn: "#9A4A00"
  err: "#B3261E"
typography:
  display:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.75rem, min(1rem + 4.2vw, 8.4svh), 5.5rem)"
    fontWeight: 600
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.25rem, 1.4rem + 3.4vw, 4.5rem)"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "-0.035em"
  accent:
    fontFamily: "Instrument Serif, Georgia, serif"
    fontSize: "1.08em"
    fontWeight: 400
    lineHeight: 0.9
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.375rem, 1.1rem + 0.8vw, 1.75rem)"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.02em"
  lede:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.0625rem, 1rem + 0.35vw, 1.25rem)"
    fontWeight: 400
    lineHeight: 1.55
  body:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Geist Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.75rem"
    fontWeight: 500
    letterSpacing: "0.08em"
  button:
    fontFamily: "Geist Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.8125rem"
    fontWeight: 500
    letterSpacing: "0.08em"
rounded:
  tag: "4px"
  control: "6px"
  bar: "10px"
  card: "12px"
  panel: "14px"
spacing:
  arrow-gap: "4px"
  grid: "12px"
  frame: "clamp(8px, 1.2vw, 16px)"
  gutter: "clamp(20px, 4vw, 56px)"
  section: "clamp(72px, 9vw, 136px)"
  container: "1320px"
components:
  button-primary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "0 20px"
    height: "50px"
  button-primary-hover:
    backgroundColor: "{colors.fog}"
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "0 20px"
    height: "50px"
  button-ink-hover:
    backgroundColor: "{colors.navy}"
  button-arrow:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
    size: "50px"
  button-arrow-hover:
    backgroundColor: "{colors.signal-deep}"
  input-field:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: "13px 15px"
    height: "52px"
  input-zip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0 16px"
    height: "52px"
  card-paper:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "26px"
  panel-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.panel}"
  nav-bar:
    backgroundColor: "rgba(6, 8, 26, 0.9)"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.bar}"
    padding: "8px 8px 8px 12px"
---

# Design System: MRR Painting Services

## Overview

**Creative North Star: "The Coastal Spec Sheet"**

A house painter's site laid out like an engineering firm's spec sheet. Every section is an inset rounded panel sitting in a fog-gray frame, so the page reads as a stack of plates rather than a scroll of full-bleed bands. Paper-white, deep ink and logo-navy panels alternate; signal blue appears only where something can be pressed or has just happened.

Type does the emotional work and the layout stays engineered. Headlines are tight Hanken Grotesk 600, and the human half of each line turns into Instrument Serif italic. Geist Mono carries data: nav links, button labels, legends. Mono never sits above a heading as a label.

The signature is the ZIP checker card in the hero: type a ZIP and get an instant in-area answer that prefills the estimate form. The one authored motion moment is the hero headline entrance, three lines rising out of a soft blur in sequence. Everything else either rises a few pixels into place or sits still. Density is medium: 12px gutters between cards, generous section padding, large tap targets for an older audience.

**Key Characteristics:**
- Fog frame with inset rounded panels (paper, ink, navy, fog-2), never full-bleed bands.
- Square signal-blue arrow block fused to a mono label box: the only button shape.
- Grotesk headline that turns into serif italic for its emotional half.
- Mono for data placed below or beside copy, never as an eyebrow above it.
- The MRR badge as a faint watermark on dark panels.
- One authored motion moment (the hero headline entrance). Everything else is a quiet transform.

## Colors

A cool, blue-on-fog palette: two near-black blues for depth, one logo navy, one MRR blue for text accents and one bright signal blue saved for action.

### Primary
- **Signal Blue** (signal): the arrow block on every button, the ZIP submit, checked progress segments, the open FAQ icon, focus rings and the caret. It marks what you can press or what just changed, nothing else.
- **Signal Deep** (signal-deep): hover state of the arrow block and the ZIP submit, and the primary tab of the mobile action bar.

### Secondary
- **MRR Blue** (mrr-blue): the brand blue from the logo. Used for text-level accents on light panels: link arrows, review stars, FAQ question hover.
- **Logo Navy** (navy): the logo's navy. Navy panels, hover state of ink buttons, checked choice borders and fills, line illustrations in the process steps, the scrollbar thumb, text selection.

### Neutral
- **Ink** (ink): darkest surface (hero base, ink panels, dark service cards, drawer) and the body text color on light panels. All photo scrims are built from Ink at varying alpha.
- **Fog** (fog): the page ground and frame color, also light insets inside white panels.
- **Fog Deep** (fog-2): the alternate light panel (process) and the map backdrop while the embedded map loads.
- **Paper** (paper): white panels and cards, the primary button label box, input fills.
- **Slate Muted** (muted): secondary copy on light panels (ledes, answers, hints, card descriptions).
- **On-Dark** (on-dark) and **On-Dark Muted** (on-dark-muted): primary and secondary text on ink and navy panels.
- Hairlines are Ink at 12% on light panels and On-Dark at 16% on dark panels. Field borders are a mid gray-blue (#B7BDCC).

### State
- **OK / Warn / Err** (ok, warn, err): ZIP results and form validation on light panels. On dark panels the same states lighten (#8FE3B5, #FFC98A, #FFB4AB).

### Named Rules
**The Signal Is For Action Rule.** Signal Blue appears only on pressable elements, focus, and confirmed state. It is never a heading color, a background panel, or decoration.

**The Two Blues Rule.** MRR Blue is the text accent on light panels. Signal Blue is the action color. They do not swap roles.

## Typography

**Display Font:** Hanken Grotesk, variable 100 to 900, shipped at 400 to 600 (fallback ui-sans-serif, system-ui)
**Accent Font:** Instrument Serif Italic 400 (fallback Georgia)
**Label/Mono Font:** Geist Mono 500 (fallback ui-monospace, SFMono-Regular, Menlo)

**Character:** A tight, confident grotesk that breaks into a soft editorial italic mid-line, held in place by a technical mono for data. Precise but warm.

### Hierarchy
- **Display** (600, clamp to 5.5rem, also capped at 8.4svh, line-height 0.98, -0.035em): the hero headline only, three lines that stack from 900px up.
- **Headline** (600, clamp 2.25rem to 4.5rem, line-height 1, -0.035em, balanced wrap): every section title. The contact and estimate headlines run a smaller clamp (to 3rem and 3.25rem).
- **Accent** (Instrument Serif italic 400, 1.08em of its parent, line-height 0.9, -0.01em): the closing phrase of Display and Headline. On the hero it is tinted #DCE6FF.
- **Title** (600, clamp 1.375rem to 1.75rem, line-height 1.15, -0.02em): card and step titles. Q&A questions and FAQ summaries sit just under it (600, up to 1.375rem and 1.3125rem, -0.015em).
- **Lede** (400, clamp 1.0625rem to 1.25rem, line-height 1.55, max 60ch, Slate Muted): the paragraph paired with a section headline.
- **Body** (400, 1.0625rem, line-height 1.6): running copy. Answers cap at 60ch, FAQ answers at 70ch.
- **Label** (Geist Mono 500, 0.75rem, 0.08em, uppercase): nav links, spec labels, legends, footer bottom line.
- **Action** (Geist Mono 500, 0.8125rem, 0.01em, Title Case, no uppercase transform): button labels, arrow links, the form Back control and the mobile action bar.

**The Title Case Rule.** Every heading and every button or arrow link is written in American Title Case (AP style: articles, conjunctions and prepositions of three letters or fewer stay lowercase unless first). Body copy stays in sentence case.

**The No Orphans Rule.** No text block may end on a single word. Headings use text-wrap: balance, body text uses text-wrap: pretty, and main.js binds the last two words of every text block with a non-breaking space so the rule holds in every browser.

**The Responsive Rule.** Every grid track that collapses uses minmax(0, 1fr) so long content never widens the page. Button labels may wrap under 420px. The hero headline keeps its three lines from 600px up, sized to its own column with container units, and compacts on short landscape screens so the primary button stays in the first view. The footer runs four columns from 1200px, brand plus three columns from 561px, and one column on phones.

### Named Rules
**The Turn Rule.** Every Headline and the Display line turn into Instrument Serif italic for their emotional closing phrase (one turn per heading, at the end). The serif is never used on its own for body, labels or buttons.

**The No Eyebrow Rule.** No small mono label sits above any heading, title or value. Section kickers, step numbers and "Contact / Company" style tags are not used. Where a label is needed for meaning, it is screen-reader only and the visible text describes itself ("Founded in 2015", "Based in South Yarmouth, MA").

**The Data Below Rule.** Mono appears below or beside copy as data: spec rows with the label left and the value right (hairline-divided), captions, legends, button labels. Service cards carry no mono line: heading, body copy and a link arrow only.

## Layout

The page is a vertical stack of framed sections. Each section is wrapped in a fog frame (clamp 8px to 16px) and holds one inset panel; consecutive frames drop their top padding so panels sit one frame apart. Panels hold a centered container (max 1320px, side gutter clamp 20px to 56px) with section padding of clamp 72px to 136px.

Inside panels, content sits on 12px-gap grids: a 12-column service bento (7+5, then 4+4+4, then a full-width split card), a 1.3fr / 0.7fr work grid with a three-up row below, two-column reviews, about and contact splits, and a three-up process row.

**Section intro.** Every section opens with a single centered column: headline centered, lede centered below it (20px gap), the block capped at 860px and centered in the container, the lede capped at 58ch, then clamp 40px to 64px before the content. It stays one column at every width.

**Hero.** One ink panel at the full viewport height minus the frame, photo under an Ink scrim, content anchored to the bottom: copy left, a compact ZIP card right (300px to 392px). Under 900px the card drops below the copy and the scrim turns vertical.

**Responsive.** Breakpoints in use: 1120px (nav links hide), 1000px and 900px (bento and splits collapse), 860px, 760px, 720px (mobile nav and fixed bottom action bar with call, text and estimate), 640px, 600px, 560px and 520px (choices and fact grids go single column). Tap targets are at least 44px, primary controls 48px to 52px.

### Named Rules
**The Inset Plate Rule.** No section runs edge to edge. Every surface is a rounded panel inside the fog frame, including the hero and footer.

## Elevation & Depth

Flat by default. Depth comes from tonal layering (fog ground, paper and ink plates, fog cards inside paper panels) and from photo scrims built from Ink. There is one shadow, and it is functional: under the floating mobile action bar. A fine paper grain sits over the whole page (fixed SVG fractal noise, overlay blend, 22% opacity, about 2 levels of variation on the fog ground). It reads as texture on fog, ink and navy, leaves pure white cards clean, never catches clicks, and switches off for prefers-contrast: more and print. The nav floats on a translucent ink bar with a 12px backdrop blur.

### Shadow Vocabulary
- **Floating bar** (`box-shadow: 0 12px 30px -10px rgba(6,8,26,.6)`): the fixed mobile action bar.

### Named Rules
**The Plates Not Shadows Rule.** Cards and panels never carry a drop shadow. Separate surfaces with tone and the 12px gap.

## Shapes

Soft engineered corners on a strict ladder: panels 14px, cards and media tiles 12px, the nav bar, choice tiles and fact grid 10px, controls and button halves 6px, image tags 4px. Circles are reserved for the before/after knob and the Q&A check mark. Hairline rules (1px) divide Q&A rows, FAQ items and footer sections. The button is two separate rounded rectangles sitting 4px apart, never a pill.

## Components

### Buttons
Character: a label box and a square arrow block, side by side with a 4px gap, like a spec-sheet tab.
- **Shape:** both halves 6px radius, 50px tall. The arrow block is a 50px square.
- **Primary (light):** Paper label box with Ink mono label, Signal Blue arrow block with a white arrow. Used on dark panels and the hero.
- **Ink:** Ink label box with On-Dark label, same Signal arrow. Used on light panels.
- **Ghost:** transparent halves with a 1px On-Dark 50% inset line, for secondary actions on dark (text us).
- **Outline:** transparent halves with a 1px Ink 35% inset line, for secondary actions on light.
- **Hover / Focus:** the arrow slides 3px right and the block deepens to Signal Deep. Light labels go to Fog, ink labels to Navy, ghost and outline fill faintly. Focus is a 2px Signal outline at 3px offset. Loading spins the arrow icon.
- **Link arrow:** MRR Blue mono Title Case text with a trailing arrow that slides on hover, for in-card links.

### Cards / Containers
- **Corner Style:** 12px.
- **Background:** Paper inside Fog panels, Fog inside Paper panels, Ink for photo and featured cards.
- **Shadow Strategy:** none (see Elevation).
- **Photo cards:** image fills the card under an Ink gradient scrim from the bottom, copy anchored low, a slow 1.03 scale on hover.
- **Internal Padding:** clamp 22px to 34px, 26px on review cards.
- **Service cards:** heading, body copy, link arrow. All six are photo cards with an ink scrim, no mono line and no table.

### Inputs / Fields
- **Style:** Paper fill, 1px #B7BDCC border, 6px radius, 52px tall. The ZIP input uses Geist Mono at 1.125rem with 0.12em tracking.
- **Focus:** 2px Signal outline at 1px offset.
- **Error:** border and message in Err. Choices are 56px tiles with a 1px border and a drawn radio or checkbox; checked tiles take a Navy border, Navy mark and a pale #F2F4FB fill.
- **Progress:** three 4px bars that fill Signal as steps complete.

### Process Steps
Three cards whose color advances with the process (12px radius, 12px gap, stacked under 860px), no icons: step 1 Paper with a Logo Navy numeral, step 2 Logo Navy with on-dark text, step 3 Signal Deep as the highlight with white text. Each card: a large Instrument Serif italic numeral (up to 5rem) over a hairline, the step title (600, up to 1.75rem), copy, and a concrete action pinned to the bottom (real links such as "Use the form" and the phone number, a hard fact such as the working hours, or "Start your project" to the form on the last card). Signal Deep rather than Signal keeps white text above 4.5:1.

### Navigation
A translucent ink bar (90% alpha, 10px radius, 12px blur) floating inside the top edge of the hero panel. It shows the badge logo only, with no wordmark text (68px wide, 54px on mobile). Mono uppercase links at 86% opacity that go full and underline on hover, a phone chip, and the primary button. Links hide under 1120px. Under 720px the bar keeps the logo, a phone icon and a menu button that opens a full-screen ink drawer with large grotesk links.

### ZIP Checker Card (signature)
A Paper card at the bottom right of the hero: a short question, a 5-digit ZIP field with a square signal-blue submit, and a live result line in state colors (in area, outside area, invalid). An in-area or outside result reveals a link into the estimate form and prefills its ZIP field. The same 52-ZIP list lives in js/zips.js.

### Photos
The cabinet and wall restoration service cards use licensed photographic illustrations selected on 2026-12-11: cabinet preparation by Matt Adams and wall skim coating by Tima Miroshnichenko. Preserve their original lighting and colors. Only crop, resize and compress these photographs; do not apply generative edits. Keep the cabinet work near the top of its crop and the wall worker toward the right. Source and license records are in `_source-images/service-candidates/SOURCES.md` and the image sidecars. These are service illustrations, not MRR portfolio photos.
At the user's explicit request on 2026-12-11, the commercial card now uses a generated documentary-style illustration of a painter repainting an established retail storefront. Visible glazing, a sales counter and protected display shelving communicate commercial work. Asset: `svc-commercial-storefront-v2.webp`. Original, generation prompt and provenance are in `_source-images/commercial-storefront-generation/`. It is an illustrative scene, not a real MRR project; do not use it as portfolio evidence.
Photos carry no caption overlay and no labels. The image speaks alone, described only in its alt text. The work gallery opens with one large lead photo (4:3) beside two stacked shots, then a row of three.

### Badge Watermark
The white MRR badge, oversized (up to 760px) and set at 5% to 7% opacity, bleeding off a corner of dark panels (about, footer). Never on light panels, never above 7%.

### Inner Pages

- **Legal and 404 pages** (`/privacy-policy`, `/terms-of-use`, `404.html`) reuse the nav, drawer, footer and mobile bar with root absolute links (`/#services`). The header is an ink `.pagehead` panel with the badge watermark, an `h1.h2` with an italic serif turn and a `.lede`. The body is a white `.doc` panel with a 70ch `.doc__body` column. The 404 adds a `.lost` grid of four quick links.
- **Contact card** (`/redirect`, noindex) is a standalone ink `.bcard` on fog, 480px max. Each row is a 64px tap target: signal blue icon square, label and value, arrow. "Save Our Contact" downloads `/assets/mrr-painting-services.vcf`. A Facebook row is ready in the generator and stays out until the page exists.
- Pages are generated by `build_pages.py` (kept outside the site). Edit the generator and rebuild, not the HTML.
- **URLs never show .html.** `.htaccess` redirects `/page.html` to `/page` and serves the file internally.
- **Cache busting:** CSS and JS load with `?v=YYYYMMDD` and are cached for a year. Change the number on every deploy. HTML always revalidates.

## Do's and Don'ts

### Do:
- **Do** wrap every section in the fog frame as a rounded inset panel (14px), including hero and footer.
- **Do** build every button as a mono label box plus a square Signal Blue arrow block, 4px apart, 50px tall.
- **Do** open sections with a centered intro: headline centered, lede centered below it (block max 860px, lede max 58ch).
- **Do** end each headline with an Instrument Serif italic turn.
- **Do** place mono data below or beside copy, as in spec rows with label left and value right. Keep service cards to heading, body copy and link.
- **Do** keep scroll reveals transform-only (rise 28px, 1s, cubic-bezier(0.16, 1, 0.3, 1)) and visible by default without JS.
- **Do** honor reduced motion: no reveals, the hero headline shown at rest, near-zero transitions.
- **Do** use real MRR job photos (no visible caption or label, per the client). Real photos now fill the hero, the interior, exterior and stairs cards, the about photo and all six work shots. Stock still stands in for the cabinet, wall and ceiling, and commercial cards until the client sends matching photos. Strip EXIF and location data from every client photo.
- **Do** write copy in US English with no em or en dashes and no semicolons. Name a town only in the business address (South Yarmouth, MA).

### Don't:
- **Don't** put any small label, kicker, number or eyebrow above a heading, title or value.
- **Don't** show a wordmark next to the badge in the nav. The badge alone is the brand.
- **Don't** use Signal Blue for headings, panel backgrounds or decoration.
- **Don't** add drop shadows to cards or panels, or use pill-shaped buttons.
- **Don't** run full-bleed bands or edge-to-edge photos outside a panel.
- **Don't** add a second authored motion moment. The hero headline entrance is the only one.
- **Don't** anchor marketing copy on a specific town, and don't fabricate reviews, ratings, counts, partnerships or project photos.
- **Don't** place the badge watermark on light panels or above 7% opacity.
