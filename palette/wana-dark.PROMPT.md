# Work order — implement Wana Dark (dark)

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
    "contrast": "6.67:1",
    "hex": "#f29e5b",
    "oklch": "oklch(77.0% 0.13 58.0)",
    "role": "Identity, links, focus"
  },
  "bg": {
    "contrast": "9.79:1",
    "hex": "#232c2f",
    "oklch": "oklch(28.5% 0.014 225.0)",
    "role": "Page canvas"
  },
  "bgDim": {
    "contrast": "10.94:1",
    "hex": "#1c2326",
    "oklch": "oklch(25.0% 0.012 225.0)",
    "role": "Sunken area, sidebar"
  },
  "border": {
    "contrast": "5.54:1",
    "hex": "#465256",
    "oklch": "oklch(43.0% 0.016 218.0)",
    "role": "Dividers, outlines"
  },
  "error": {
    "contrast": "5.24:1",
    "hex": "#e78070",
    "oklch": "oklch(71.0% 0.13 30.0)",
    "role": "Destructive, invalid"
  },
  "faint": {
    "contrast": "3.95:1",
    "hex": "#798a8a",
    "oklch": "oklch(62.0% 0.02 195.0)",
    "role": "Placeholder, comments"
  },
  "info": {
    "contrast": "6.26:1",
    "hex": "#80b1da",
    "oklch": "oklch(74.0% 0.08 245.0)",
    "role": "Neutral information"
  },
  "muted": {
    "contrast": "6.15:1",
    "hex": "#9caeac",
    "oklch": "oklch(73.5% 0.02 190.0)",
    "role": "Secondary text, metadata"
  },
  "overlay": {
    "contrast": "7.24:1",
    "hex": "#354144",
    "oklch": "oklch(36.5% 0.016 220.0)",
    "role": "Popups, tooltips, hover"
  },
  "success": {
    "contrast": "6.81:1",
    "hex": "#98be84",
    "oklch": "oklch(76.0% 0.09 135.0)",
    "role": "Positive status"
  },
  "surface": {
    "contrast": "8.50:1",
    "hex": "#2c363a",
    "oklch": "oklch(32.5% 0.015 222.0)",
    "role": "Cards, panels, inputs"
  },
  "syntax-class": {
    "contrast": "6.83:1",
    "hex": "#75c0c0",
    "oklch": "oklch(76.0% 0.075 195.0)",
    "role": "Classes (falls back to type)"
  },
  "syntax-comment": {
    "contrast": "6.15:1",
    "hex": "#9caeac",
    "oklch": "oklch(73.5% 0.02 190.0)",
    "role": "Comments, docstrings"
  },
  "syntax-constant": {
    "contrast": "5.49:1",
    "hex": "#d08dac",
    "oklch": "oklch(72.0% 0.09 350.0)",
    "role": "Constants, booleans"
  },
  "syntax-function": {
    "contrast": "8.41:1",
    "hex": "#e8c270",
    "oklch": "oklch(83.0% 0.11 85.0)",
    "role": "Functions"
  },
  "syntax-keyword": {
    "contrast": "6.67:1",
    "hex": "#f29e5b",
    "oklch": "oklch(77.0% 0.13 58.0)",
    "role": "Keywords, control flow"
  },
  "syntax-macro": {
    "contrast": "5.24:1",
    "hex": "#e78070",
    "oklch": "oklch(71.0% 0.13 30.0)",
    "role": "Macros, decorators (falls back to keyword)"
  },
  "syntax-method": {
    "contrast": "8.41:1",
    "hex": "#e8c270",
    "oklch": "oklch(83.0% 0.11 85.0)",
    "role": "Methods (falls back to function)"
  },
  "syntax-namespace": {
    "contrast": "5.59:1",
    "hex": "#b497cb",
    "oklch": "oklch(72.0% 0.08 310.0)",
    "role": "Modules (falls back to type)"
  },
  "syntax-number": {
    "contrast": "5.49:1",
    "hex": "#d08dac",
    "oklch": "oklch(72.0% 0.09 350.0)",
    "role": "Numbers"
  },
  "syntax-operator": {
    "contrast": "5.23:1",
    "hex": "#c19375",
    "oklch": "oklch(70.0% 0.07 55.0)",
    "role": "Operators"
  },
  "syntax-parameter": {
    "contrast": "9.79:1",
    "hex": "#e5d4b5",
    "oklch": "oklch(87.5% 0.045 82.0)",
    "role": "Parameters (falls back to variable)"
  },
  "syntax-property": {
    "contrast": "6.26:1",
    "hex": "#80b1da",
    "oklch": "oklch(74.0% 0.08 245.0)",
    "role": "Fields (falls back to variable)"
  },
  "syntax-punctuation": {
    "contrast": "6.15:1",
    "hex": "#9caeac",
    "oklch": "oklch(73.5% 0.02 190.0)",
    "role": "Punctuation (falls back to faint)"
  },
  "syntax-string": {
    "contrast": "6.81:1",
    "hex": "#98be84",
    "oklch": "oklch(76.0% 0.09 135.0)",
    "role": "Strings, text literals"
  },
  "syntax-type": {
    "contrast": "6.83:1",
    "hex": "#75c0c0",
    "oklch": "oklch(76.0% 0.075 195.0)",
    "role": "Types, structs"
  },
  "syntax-variable": {
    "contrast": "9.79:1",
    "hex": "#e5d4b5",
    "oklch": "oklch(87.5% 0.045 82.0)",
    "role": "Variables"
  },
  "text": {
    "contrast": "9.79:1",
    "hex": "#e5d4b5",
    "oklch": "oklch(87.5% 0.045 82.0)",
    "role": "Body text"
  },
  "warning": {
    "contrast": "8.41:1",
    "hex": "#e8c270",
    "oklch": "oklch(83.0% 0.11 85.0)",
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
7. To raise contrast, raise the lightness of the text. Do not raise chroma.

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
