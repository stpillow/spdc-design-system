---
name: spdc
version: "0.2"
colors:
  navy: "#001A57"
  ink: "#0B0B0D"
  green: "#009A4E"
  paper: "#FFFFFF"
  surface: "#F3F5FA"
  green-bright: "#00B85C"
  navy-lift: "#06255F"
  struck: "#8995B3"
  struck-light: "#6A6E78"
  on-dark: "#FFFFFF"
  on-dark-dim: "#C4CAD8"
  on-dark-muted: "#8A97B8"
  on-dark-faint: "#6B79A3"
  on-light: "#0B0B0D"
  on-light-dim: "#45474E"
  on-light-muted: "#6A6E78"
typography:
  display:
    fontFamily: Fraunces
    fontWeight: 600
    fontSize: 60px
    lineHeight: 1.05
    letterSpacing: -0.005em
    fontVariation: "'SOFT' 0, 'WONK' 0"
  h1: { fontFamily: Fraunces, fontWeight: 600, fontSize: 44px, lineHeight: 1.05 }
  h2: { fontFamily: Fraunces, fontWeight: 600, fontSize: 32px, lineHeight: 1.15 }
  h3: { fontFamily: Fraunces, fontWeight: 600, fontSize: 24px, lineHeight: 1.2 }
  lead: { fontFamily: IBM Plex Sans, fontWeight: 400, fontSize: 20px, lineHeight: 1.4 }
  body: { fontFamily: IBM Plex Sans, fontWeight: 400, fontSize: 16px, lineHeight: 1.5 }
  small: { fontFamily: IBM Plex Sans, fontWeight: 400, fontSize: 14px, lineHeight: 1.45 }
  label: { fontFamily: IBM Plex Mono, fontWeight: 400, fontSize: 12px, lineHeight: 1.4, letterSpacing: 0.22em }
  stat: { fontFamily: Fraunces, fontWeight: 600, fontSize: 80px, lineHeight: 1 }
rounded:
  none: 0px
  sm: 2px
  md: 4px
spacing:
  "1": 4px
  "2": 8px
  "3": 12px
  "4": 16px
  "6": 24px
  "8": 32px
  "12": 48px
  "16": 64px
  "24": 96px
  "32": 128px
---

# spdc design system

The visual identity of Shawn Pillow / spdc industries. `tokens.json` is the source of truth; this file mirrors it for tools that read `DESIGN.md`. Change `tokens.json` first, then this file and `tokens.css`.

## Overview

Minimal, dark-dominant and cool. Duke navy is the default ground, matte ink is for the starkest beats, and one light breather per sequence marks a turn. Precision in type and spacing is the polish; there is nowhere to hide a default.

## Colors

- **Grounds are flat.** No gradients, glows, halos or glass, anywhere.
- **Green is rationed.** Exactly one green accent per surface: the key word. Plus the seam tick and, on a matchup, the vs-divider and the winner's underline. Green means "the point", never decoration.
- **Never color alone.** Meaning always has a second channel: a word, a mark, an underline or a strike.
- **No gray on a colored ground.** On navy use the on-dark text colors, which are tinted toward navy.

Contrast floors (WCAG AA, from `python3 scripts/contrast.py`):

| Pair | Ratio | Rule |
|---|---|---|
| green on navy | 4.46 | Large text only (24px+, or bold 19px+). Smaller green on dark uses green-bright (6.23). |
| green on paper / surface | 3.66 / 3.36 | Large text only. Never small green text on light. |
| green-bright on paper / surface | 2.62 / 2.40 | Never as text on light. Rules and underlines only. |
| on-dark-faint on navy / navy-lift | 3.80 / 3.40 | Non-essential large text only. |
| on-dark-muted on navy-lift | 5.01 | Fine. |
| struck on paper / surface | 2.99 / 2.75 | Fails; use struck-light on light grounds. |

## Typography

- **Fraunces** for display: weight about 600, optical sizing on, `SOFT 0, WONK 0`, upright. Never italic at display size. Hero headlines about 8 words at most.
- **IBM Plex Sans** for subheads and body.
- **IBM Plex Mono** for short labels only: uppercase, tracked 0.22em to 0.28em, 4 words at most.
- Use the scale steps only. Tracking never tighter than -0.01em.
- Web reading: body 16px or more, line-height about 1.5, lines of 65 to 75 characters, left-aligned.

## Layout

4px spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Proximity carries grouping. More space above a heading than below it. Nothing touches an edge. Left-align display type.

## Shapes

Radii 0, 2 and 4px. Sharp is the default. One edge per surface: a hairline border or a shadow, never both. No nested cards, side-tab stripes, icon tiles above headings, identical card grids or decorative backgrounds.

## Components

- **Matchup seam.** A quiet vertical hairline that becomes the literal "X vs. Y" divider where a matchup is the point. One per piece, and both sides must be real options.
- **Kicker and index.** Decks only, paired, where order is real. Never on web or docs.
- **Stat callout.** One per surface, always with a line that makes it mean something.
- **Brand mark.** `SP` in mono, bottom-left, muted, on slides.

## Motion

150ms for small state changes, 200ms for panels, ease-out `cubic-bezier(0.2, 0, 0, 1)`. Transforms and opacity only. Content is visible without JavaScript. Respect `prefers-reduced-motion`.

## Do's and Don'ts

- Do keep one ground dominant.
- Do pair every colored state with a word or a shape.
- Don't use warm cream or beige grounds; the system is cool.
- Don't hand-code illustrations or mascots.
- Don't center body text.
- Don't let a design tool become the source of truth; tokens live here.
