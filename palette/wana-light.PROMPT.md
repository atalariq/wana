# Work order — implement Wana Light (light)

You are implementing a UI on top of an existing palette. Use the tokens below.
Do not invent colours, and do not "improve" a token unless the task says so.

## Context

- The accent mapping carries the identity: `orange`.
- OKLCH is canonical. Hex is only for targets that cannot parse `oklch()`.
- Balance matters more than maximum contrast: this is meant for long sessions.

## Palette

`contrast` is the token against `--bg`; for the five neutrals it is `--text`
against that surface.

```json
{
  "accent": {
    "contrast": "5.25:1",
    "hex": "#985108",
    "oklch": "oklch(51.0% 0.12 57.0)",
    "role": "Identity, links, focus"
  },
  "bg": {
    "contrast": "15.28:1",
    "hex": "#f4f0e7",
    "oklch": "oklch(95.5% 0.012 85.0)",
    "role": "Page canvas"
  },
  "bgDim": {
    "contrast": "14.11:1",
    "hex": "#ece7de",
    "oklch": "oklch(93.0% 0.013 84.0)",
    "role": "Sunken area, sidebar"
  },
  "border": {
    "contrast": "10.25:1",
    "hex": "#ccc6bd",
    "oklch": "oklch(83.0% 0.015 80.0)",
    "role": "Dividers, outlines"
  },
  "error": {
    "contrast": "6.71:1",
    "hex": "#972f27",
    "oklch": "oklch(46.0% 0.14 28.0)",
    "role": "Destructive, invalid"
  },
  "faint": {
    "contrast": "3.49:1",
    "hex": "#847f78",
    "oklch": "oklch(60.0% 0.012 75.0)",
    "role": "Placeholder, comments"
  },
  "info": {
    "contrast": "5.72:1",
    "hex": "#316287",
    "oklch": "oklch(48.0% 0.08 243.0)",
    "role": "Neutral information"
  },
  "muted": {
    "contrast": "5.74:1",
    "hex": "#625d56",
    "oklch": "oklch(48.0% 0.012 70.0)",
    "role": "Secondary text, metadata"
  },
  "overlay": {
    "contrast": "12.12:1",
    "hex": "#dcd7cd",
    "oklch": "oklch(88.0% 0.015 82.0)",
    "role": "Popups, tooltips, hover"
  },
  "success": {
    "contrast": "5.25:1",
    "hex": "#4e6c34",
    "oklch": "oklch(49.5% 0.09 132.0)",
    "role": "Positive status"
  },
  "surface": {
    "contrast": "13.34:1",
    "hex": "#e6e1d7",
    "oklch": "oklch(91.0% 0.014 83.0)",
    "role": "Cards, panels, inputs"
  },
  "syntax-class": {
    "contrast": "5.22:1",
    "hex": "#266e6e",
    "oklch": "oklch(49.5% 0.07 195.0)",
    "role": "Classes (falls back to type)"
  },
  "syntax-comment": {
    "contrast": "5.74:1",
    "hex": "#625d56",
    "oklch": "oklch(48.0% 0.012 70.0)",
    "role": "Comments, docstrings"
  },
  "syntax-constant": {
    "contrast": "6.06:1",
    "hex": "#874465",
    "oklch": "oklch(48.0% 0.1 350.0)",
    "role": "Constants, booleans"
  },
  "syntax-function": {
    "contrast": "5.24:1",
    "hex": "#805e0b",
    "oklch": "oklch(50.5% 0.1 83.0)",
    "role": "Functions"
  },
  "syntax-keyword": {
    "contrast": "5.25:1",
    "hex": "#985108",
    "oklch": "oklch(51.0% 0.12 57.0)",
    "role": "Keywords, control flow"
  },
  "syntax-macro": {
    "contrast": "6.71:1",
    "hex": "#972f27",
    "oklch": "oklch(46.0% 0.14 28.0)",
    "role": "Macros, decorators (falls back to keyword)"
  },
  "syntax-method": {
    "contrast": "5.24:1",
    "hex": "#805e0b",
    "oklch": "oklch(50.5% 0.1 83.0)",
    "role": "Methods (falls back to function)"
  },
  "syntax-namespace": {
    "contrast": "5.95:1",
    "hex": "#6a5180",
    "oklch": "oklch(48.0% 0.08 308.0)",
    "role": "Modules (falls back to type)"
  },
  "syntax-number": {
    "contrast": "6.06:1",
    "hex": "#874465",
    "oklch": "oklch(48.0% 0.1 350.0)",
    "role": "Numbers"
  },
  "syntax-operator": {
    "contrast": "6.45:1",
    "hex": "#774c32",
    "oklch": "oklch(46.0% 0.07 52.0)",
    "role": "Operators"
  },
  "syntax-parameter": {
    "contrast": "15.28:1",
    "hex": "#1f1915",
    "oklch": "oklch(22.0% 0.012 60.0)",
    "role": "Parameters (falls back to variable)"
  },
  "syntax-property": {
    "contrast": "5.72:1",
    "hex": "#316287",
    "oklch": "oklch(48.0% 0.08 243.0)",
    "role": "Fields (falls back to variable)"
  },
  "syntax-punctuation": {
    "contrast": "5.74:1",
    "hex": "#625d56",
    "oklch": "oklch(48.0% 0.012 70.0)",
    "role": "Punctuation (falls back to faint)"
  },
  "syntax-string": {
    "contrast": "5.25:1",
    "hex": "#4e6c34",
    "oklch": "oklch(49.5% 0.09 132.0)",
    "role": "Strings, text literals"
  },
  "syntax-type": {
    "contrast": "5.22:1",
    "hex": "#266e6e",
    "oklch": "oklch(49.5% 0.07 195.0)",
    "role": "Types, structs"
  },
  "syntax-variable": {
    "contrast": "15.28:1",
    "hex": "#1f1915",
    "oklch": "oklch(22.0% 0.012 60.0)",
    "role": "Variables"
  },
  "text": {
    "contrast": "15.28:1",
    "hex": "#1f1915",
    "oklch": "oklch(22.0% 0.012 60.0)",
    "role": "Body text"
  },
  "warning": {
    "contrast": "5.24:1",
    "hex": "#805e0b",
    "oklch": "oklch(50.5% 0.1 83.0)",
    "role": "Caution"
  }
}
```

## Foundations

| Decision | Value |
|---|---|
| Typefaces | `Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif` / `Fira Code, ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace` |
| Type scale | 16px base, 1.25× ratio, steps -1…4 |
| Weights | 400 / 500 / 700 |
| Line heights | 1.25 tight, 1.6 body, 1.8 loose |
| Measure | 65ch |
| Spacing | 4 / 8 / 12 / 16 / 24 / 40 / 64 px |
| Motion | 150ms fast, 250ms base, `ease` |

Use the scale and spacing ramp instead of ad-hoc values. Scheme targets ignore
this block; the native format, DESIGN.md and PROMPT.md carry it.

## Hard rules

1. Use semantic tokens: `--bg`, `--surface`, `--overlay`, `--border`,
   `--text`, `--muted`, `--accent`, `--success`, `--warning`, `--error`,
   `--info`. No raw hex in components.
2. Every neutral shares one hue family. Do not mix warm and cool neutrals on the
   same screen.
3. Minimum contrast: 4.5:1 for body text, 3:1 for large text and UI boundaries,
   7:1 for primary reading text.
4. Do not add a hue. If a sixth colour is needed, derive it from lightness or
   chroma of an existing one.
5. Do not invert the light palette to get dark. Both are designed.
6. Status must not be conveyed by colour alone. Add an icon, a label, or a
   pattern.
7. To raise contrast, lower the lightness of the text. Do not raise chroma.

## Known exceptions

- None. Every audited pair passes.

## Expected mapping

| Need | Token |
|---|---|
| Page background | `--bg` |
| Card, panel, input | `--surface` |
| Popover, tooltip, hover | `--overlay` |
| Divider, outline | `--border` |
| Body text | `--text` |
| Secondary text, metadata | `--muted` |
| Placeholder, comment | `--faint` |
| Link, focus, CTA | `--accent` |
| Success / warning / error / info | `--success` / `--warning` / `--error` / `--info` |
| Code: keyword / string / function | `--syntax-keyword` / `--syntax-string` / `--syntax-function` |

## Deliverable

1. CSS custom properties under `:root`, plus `[data-theme="light"]` and
   `@media (prefers-color-scheme: dark)` if both modes are requested.
2. No hardcoded colour values in components; everything goes through `var(--token)`.
3. Comments only for decisions that are not readable from the code.
4. When done, report which contrast pairs you changed and their measured ratios.

## Do not

- Add decorative gradients, glows, or a second accent hue.
- Use pure `#fff` or `#000` for text.
- Rename or re-map tokens that were not part of the task.

## Verify

Measure the rendered pairs in the browser. If you changed a token, check the
palette file too:

```sh
themr audit --native <palette>.themr.json
```

If a pair falls under 4.5:1 for normal text, fix lightness, not chroma.
