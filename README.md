# spdc-design-system

The source of truth for the spdc visual identity: Duke navy, Whaler green (rationed), Fraunces and IBM Plex, sharp corners, flat grounds.

| File | What it is |
|---|---|
| `tokens.json` | The canonical values: color, type, spacing, radius, motion. Change this first. |
| `tokens.css` | The same values as CSS custom properties (`--spdc-*`). |
| `DESIGN.md` | The tokens and rules in the DESIGN.md layout, for tools that read it. |
| `style-guide.html` | The system shown on a page. Open it in a browser. |
| `scripts/contrast.py` | Recomputes every contrast ratio from `tokens.json`. |
| `CHANGELOG.md` | What changed, and when. |

## Using it

Web: install the repo as a dependency, pinned to a commit, and import `tokens.css`.

```bash
npm install github:stpillow/spdc-design-system#<commit>
```

```css
@import "spdc-design-system/tokens.css";
```

Or copy `tokens.css` in. Either way, build against the variables.

```css
@import "./tokens.css";

body {
  background: var(--spdc-navy);
  color: var(--spdc-on-dark);
  font-family: var(--spdc-font-text);
}
```

Fraunces and IBM Plex are free (OFL). Load them from Google Fonts or vendor them (`@fontsource-variable/fraunces`, `@fontsource/ibm-plex-sans`, `@fontsource/ibm-plex-mono`), and set Fraunces to `font-variation-settings: "SOFT" 0, "WONK" 0`.

## Changing it

1. Edit `tokens.json`.
2. Mirror the change in `tokens.css` and `DESIGN.md`.
3. After any color change, run `python3 scripts/contrast.py` and update the contrast table in `DESIGN.md`.
4. Add a line to `CHANGELOG.md`, and update the spdc-design skill, which is the copy Claude reads.

## Checking a build

```bash
npx impeccable detect <path-or-url>
```

One standing ignore, set once per repo that uses the system:

```bash
npx impeccable ignores add-value overused-font Fraunces --reason "spdc brand display face; tuned SOFT 0, WONK 0, upright"
```
