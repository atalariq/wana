# Penpot Tokens Export Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> **Implementation note:** The scheme's `base14` slot does not match the canonical `tokens/base.css` `--success` color. The `success` token is therefore hardcoded from `base.css` in the generator (and in the playground via Proposal D values) rather than derived from the scheme.

**Goal:** Add a Penpot-compatible DTCG JSON export to the Wana playground and to `tools/gen.py`, producing `themes/penpot/wana-tokens.json`.

**Architecture:** Extend the existing export pipeline in `site/app.js` and the renderer list in `tools/gen.py` with a shared DTCG structure: non-color tokens live in the `Global` set, color tokens are split into `Color/Light` and `Color/Dark` sets, and a `$themes` block lets Penpot switch between light and dark modes.

**Tech Stack:** Vanilla JavaScript (playground), Python 3 (generator), DTCG JSON, Penpot native token import.

---

## File map

| File | Responsibility |
| --- | --- |
| `site/app.js` | New `exportPenpot()` function + wiring into export UI. |
| `site/index.html` | New "Penpot" tab in the export tab bar. |
| `tools/gen.py` | New `render_penpot()` renderer registered in `RENDERERS`. |
| `tools/test_gen.py` | New test validating the generated Penpot JSON. |
| `themes/penpot/wana-tokens.json` | Generated artifact, committed after running `tools/gen.py`. |

---

## Task 1: Add Penpot export to the playground

**Files:**
- Modify: `site/app.js`
- Modify: `site/index.html`

### Step 1: Add `exportPenpot()` to `site/app.js`

Insert after `exportFigma()` (around line 736):

```javascript
/* Penpot native DTCG import format. Mirrors themes/penpot/wana-tokens.json. */
function exportPenpot() {
  const colorGroup = (pal) => {
    const out = {};
    for (const role of ROLES) {
      out[role] = { $value: pal[role], $type: "color", $description: "" };
    }
    return out;
  };

  const shadowLayer = (colorHex) => ({
    color: colorHex,
    offsetX: "0px",
    offsetY: "0px",
    blur: "0px",
    spread: "3px",
  });

  const shadowStack = (textHex) => ({
    $type: "shadow",
    $description: "",
    $value: [
      { color: textHex + "14", offsetX: "0px", offsetY: "1px", blur: "2px", spread: "0px" },
      { color: textHex + "0f", offsetX: "0px", offsetY: "4px", blur: "12px", spread: "0px" },
    ],
  });

  const lightText = state.tokens.light.text;
  const lightAccent = state.tokens.light.accent;

  const doc = {
    Global: {
      font: {
        sans: { $type: "fontFamily", $description: "", $value: 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif' },
        serif: { $type: "fontFamily", $description: "", $value: 'ui-serif, Georgia, Cambria, "Times New Roman", serif' },
        mono: { $type: "fontFamily", $description: "", $value: 'ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace' },
      },
      fontSize: {
        "step--1": { $type: "fontSize", $description: "", $value: "0.83rem" },
        "step-0": { $type: "fontSize", $description: "", $value: "1rem" },
        "step-1": { $type: "fontSize", $description: "", $value: "1.25rem" },
        "step-2": { $type: "fontSize", $description: "", $value: "1.56rem" },
        "step-3": { $type: "fontSize", $description: "", $value: "1.95rem" },
      },
      measure: {
        max: { $type: "dimension", $description: "", $value: "65ch" },
      },
      spacing: {
        "2xs": { $type: "spacing", $description: "", $value: "0.25rem" },
        xs: { $type: "spacing", $description: "", $value: "0.5rem" },
        s: { $type: "spacing", $description: "", $value: "0.75rem" },
        m: { $type: "spacing", $description: "", $value: "1rem" },
        l: { $type: "spacing", $description: "", $value: "1.5rem" },
        xl: { $type: "spacing", $description: "", $value: "2.5rem" },
        "2xl": { $type: "spacing", $description: "", $value: "4rem" },
      },
      borderRadius: {
        base: { $type: "borderRadius", $description: "", $value: "0.25rem" },
      },
      shadow: {
        default: shadowStack(lightText),
        focus: { $type: "shadow", $description: "", $value: [shadowLayer(lightAccent + "59")] },
      },
      motion: {
        fast: { $type: "duration", $description: "", $value: "0.15s" },
        base: { $type: "duration", $description: "", $value: "0.25s" },
        ease: { $type: "cubicBezier", $description: "", $value: [0.25, 0.1, 0.25, 1] },
      },
    },
    "Color/Light": { color: colorGroup(state.tokens.light) },
    "Color/Dark": { color: colorGroup(state.tokens.dark) },
    $themes: [
      {
        id: "light",
        name: "Light",
        group: "Color mode",
        selectedTokenSets: {
          Global: "enabled",
          "Color/Light": "enabled",
          "Color/Dark": "disabled",
        },
      },
      {
        id: "dark",
        name: "Dark",
        group: "Color mode",
        selectedTokenSets: {
          Global: "enabled",
          "Color/Light": "disabled",
          "Color/Dark": "enabled",
        },
      },
    ],
    $metadata: {
      tokenSetOrder: ["Global", "Color/Light", "Color/Dark"],
      activeThemes: ["Color mode/Light"],
      activeSets: ["Global", "Color/Light"],
    },
  };

  return JSON.stringify(doc, null, 2);
}
```

### Step 2: Wire `exportPenpot()` into the export dispatcher

Modify `currentExport()`:

```javascript
function currentExport() {
  if (state.exportFmt === "json") return exportJson();
  if (state.exportFmt === "figma") return exportFigma();
  if (state.exportFmt === "penpot") return exportPenpot();
  return exportCss();
}
```

Modify `exportFilename()`:

```javascript
function exportFilename() {
  const base =
    "wana-tokens-" +
    PROPOSALS[state.proposal].name.toLowerCase().replace(/\s+/g, "-");
  if (state.exportFmt === "css") return base + ".css";
  if (state.exportFmt === "figma") return base + ".figma.json";
  if (state.exportFmt === "penpot") return base + ".penpot.json";
  return base + ".json";
}
```

### Step 3: Add the Penpot tab to `site/index.html`

Add a button inside `<div class="export-tabs" id="exportTabs" role="tablist">` after the Figma tab:

```html
<button class="export-tab" data-fmt="penpot" role="tab">
  Penpot
</button>
```

### Step 4: Validate the playground export

Run a Node snippet that exercises `exportPenpot()` logic:

```bash
node -e "
const fs = require('fs');
const code = fs.readFileSync('site/app.js','utf8');
// Minimal smoke test: ensure function name exists
if (!code.includes('function exportPenpot()')) {
  console.error('exportPenpot not found');
  process.exit(1);
}
if (!code.includes('state.exportFmt === \"penpot\"')) {
  console.error('penpot dispatcher not wired');
  process.exit(1);
}
console.log('OK: playground Penpot export wired');
"
```

Expected output:

```
OK: playground Penpot export wired
```

### Step 5: Commit

```bash
git add site/app.js site/index.html
git commit -m "feat(site): add Penpot DTCG export tab"
```

---

## Task 2: Add Penpot renderer to `tools/gen.py`

**Files:**
- Modify: `tools/gen.py`

### Step 1: Add the Penpot renderer function

Insert before `RENDERERS` (around line 167):

```python
def render_penpot(s: Scheme) -> tuple[str, str]:
    """Render a Penpot-native DTCG token JSON file.

    Non-color tokens mirror tokens/base.css. Color tokens come from the scheme,
    except success which is taken from base.css because the scheme's base14
    does not match the ratified --success token.
    """
    light = _scheme("light")
    dark = _scheme("dark")

    def color_group(scheme: Scheme) -> dict:
        roles = {
            "bg": "base00",
            "surface": "base01",
            "overlay": "base02",
            "muted": "base03",
            "text": "base05",
            "accent": "base0B",
            "warning": "base09",
            "error": "base08",
            "info": "base0D",
        }
        return {
            role: {"$value": scheme.hex(slot), "$type": "color", "$description": ""}
            for role, slot in roles.items()
        }

    def shadow_stack(text_hex: str) -> dict:
        return {
            "$type": "shadow",
            "$description": "",
            "$value": [
                {
                    "color": text_hex + "14",
                    "offsetX": "0px",
                    "offsetY": "1px",
                    "blur": "2px",
                    "spread": "0px",
                },
                {
                    "color": text_hex + "0f",
                    "offsetX": "0px",
                    "offsetY": "4px",
                    "blur": "12px",
                    "spread": "0px",
                },
            ],
        }

    light_text = light.hex("base05")
    light_accent = light.hex("base0B")

    # base.css --success does not live in the base24 scheme slots, so it is
    # hardcoded from the ratified token file to keep the export canonical.
    light_colors = color_group(light)
    light_colors["success"] = {
        "$value": "#5f7a0a",
        "$type": "color",
        "$description": "",
    }
    dark_colors = color_group(dark)
    dark_colors["success"] = {
        "$value": "#9fbe5c",
        "$type": "color",
        "$description": "",
    }

    doc = {
        "Global": {
            "font": {
                "sans": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif',
                },
                "serif": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-serif, Georgia, Cambria, "Times New Roman", serif',
                },
                "mono": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace',
                },
            },
            "fontSize": {
                "step--1": {"$type": "fontSize", "$description": "", "$value": "0.83rem"},
                "step-0": {"$type": "fontSize", "$description": "", "$value": "1rem"},
                "step-1": {"$type": "fontSize", "$description": "", "$value": "1.25rem"},
                "step-2": {"$type": "fontSize", "$description": "", "$value": "1.56rem"},
                "step-3": {"$type": "fontSize", "$description": "", "$value": "1.95rem"},
            },
            "measure": {
                "max": {"$type": "dimension", "$description": "", "$value": "65ch"},
            },
            "spacing": {
                "2xs": {"$type": "spacing", "$description": "", "$value": "0.25rem"},
                "xs": {"$type": "spacing", "$description": "", "$value": "0.5rem"},
                "s": {"$type": "spacing", "$description": "", "$value": "0.75rem"},
                "m": {"$type": "spacing", "$description": "", "$value": "1rem"},
                "l": {"$type": "spacing", "$description": "", "$value": "1.5rem"},
                "xl": {"$type": "spacing", "$description": "", "$value": "2.5rem"},
                "2xl": {"$type": "spacing", "$description": "", "$value": "4rem"},
            },
            "borderRadius": {
                "base": {"$type": "borderRadius", "$description": "", "$value": "0.25rem"},
            },
            "shadow": {
                "default": shadow_stack(light_text),
                "focus": {
                    "$type": "shadow",
                    "$description": "",
                    "$value": [
                        {
                            "color": light_accent + "59",
                            "offsetX": "0px",
                            "offsetY": "0px",
                            "blur": "0px",
                            "spread": "3px",
                        }
                    ],
                },
            "motion": {
                "fast": {"$type": "duration", "$description": "", "$value": "0.15s"},
                "base": {"$type": "duration", "$description": "", "$value": "0.25s"},
                "ease": {"$type": "cubicBezier", "$description": "", "$value": [0.25, 0.1, 0.25, 1]},
            },
        },
        "Color/Light": {"color": light_colors},
        "Color/Dark": {"color": dark_colors},
        "$themes": [
            {
                "id": "light",
                "name": "Light",
                "group": "Color mode",
                "selectedTokenSets": {
                    "Global": "enabled",
                    "Color/Light": "enabled",
                    "Color/Dark": "disabled",
                },
            },
            {
                "id": "dark",
                "name": "Dark",
                "group": "Color mode",
                "selectedTokenSets": {
                    "Global": "enabled",
                    "Color/Light": "disabled",
                    "Color/Dark": "enabled",
                },
            },
        ],
        "$metadata": {
            "tokenSetOrder": ["Global", "Color/Light", "Color/Dark"],
            "activeThemes": ["Color mode/Light"],
            "activeSets": ["Global", "Color/Light"],
        },
    }

    return "themes/penpot/wana-tokens.json", json.dumps(doc, indent=2) + "\n"
```

### Step 2: Register the renderer

Add `render_penpot` to `RENDERERS`:

```python
RENDERERS = [
    render_kitty,
    render_alacritty,
    render_tty,
    render_pywal,
    render_fzf,
    render_bat,
    render_yazi_tmtheme,
    render_yazi_flavor,
    render_starship,
    render_btop,
    render_lazygit,
    render_opencode,
    render_tmux,
    render_herdr,
    render_penpot,
]
```

### Step 3: Generate the file

```bash
python3 tools/gen.py
```

Expected output includes:

```
wrote themes/penpot/wana-tokens.json
...
```

### Step 4: Verify `--check` is clean

```bash
python3 tools/gen.py --check
```

Expected output:

```
OK: N themes up to date
```

### Step 5: Exempt Penpot JSON from the generated-header test

In `tools/test_gen.py`, update `test_generated_header_present` to skip `themes/penpot/wana-tokens.json` because pure JSON cannot carry a generated banner without breaking Penpot's importer.

```python
    def test_generated_header_present(self):
        for rel, content in gen.build().items():
            if rel.endswith(".opts"):
                continue  # single-line opts file has no comment syntax
            if rel == "themes/penpot/wana-tokens.json":
                continue  # JSON artifacts imported by Penpot cannot carry banners
            self.assertIn("GENERATED", content)
```

Run the test suite to confirm the exemption is correct:

```bash
python3 -m pytest tools/test_gen.py -v
```

Expected: all tests pass.

### Step 6: Commit generator changes

```bash
git add tools/gen.py tools/test_gen.py themes/penpot/wana-tokens.json
git commit -m "feat(tools): add Penpot DTCG renderer"
```

---

## Task 3: Add tests for the Penpot renderer

**Files:**
- Modify: `tools/test_gen.py`

### Step 1: Add a test that validates the generated Penpot JSON

Append to `tools/test_gen.py` before `if __name__ == "__main__":`:

```python
    def test_penpot_is_valid_dtcg(self):
        import json

        files = gen.build()
        raw = files["themes/penpot/wana-tokens.json"]
        data = json.loads(raw)  # raises if malformed

        # Sets present
        self.assertIn("Global", data)
        self.assertIn("Color/Light", data)
        self.assertIn("Color/Dark", data)

        # Themes and metadata
        self.assertIn("$themes", data)
        self.assertIn("$metadata", data)
        self.assertEqual(
            data["$metadata"]["tokenSetOrder"],
            ["Global", "Color/Light", "Color/Dark"],
        )

        # Color roles in both modes
        for mode in ("Light", "Dark"):
            colors = data[f"Color/{mode}"]["color"]
            for role in (
                "bg",
                "surface",
                "overlay",
                "muted",
                "text",
                "accent",
                "success",
                "warning",
                "error",
                "info",
            ):
                self.assertIn(role, colors)
                self.assertEqual(colors[role]["$type"], "color")
                self.assertTrue(colors[role]["$value"].startswith("#"))

        # Non-color tokens in Global
        self.assertIn("font", data["Global"])
        self.assertIn("spacing", data["Global"])
        self.assertIn("borderRadius", data["Global"])
        self.assertIn("shadow", data["Global"])
        self.assertIn("motion", data["Global"])
        self.assertIn("measure", data["Global"])

        # Specific values from base.css
        self.assertEqual(data["Global"]["borderRadius"]["base"]["$value"], "0.25rem")
        self.assertEqual(data["Global"]["spacing"]["m"]["$value"], "1rem")

        # Success is hardcoded from base.css because the scheme slot diverges.
        self.assertEqual(data["Color/Light"]["color"]["success"]["$value"], "#5f7a0a")
        self.assertEqual(data["Color/Dark"]["color"]["success"]["$value"], "#9fbe5c")
```

### Step 2: Run the new test

```bash
python3 -m pytest tools/test_gen.py::TestGen::test_penpot_is_valid_dtcg -v
```

Expected output:

```
test_gen.py::TestGen::test_penpot_is_valid_dtcg PASSED
```

### Step 3: Run the full test suite

```bash
python3 -m pytest tools/ -v
```

Expected: all tests pass.

### Step 4: Commit

```bash
git add tools/test_gen.py
git commit -m "test(tools): validate Penpot DTCG output"
```

---

## Task 4: Verify playground and generator outputs match

**Files:**
- Read: `site/app.js`, `tools/gen.py`, `themes/penpot/wana-tokens.json`

### Step 1: Extract default Wana Penpot JSON from the playground logic

Run a Node script that evaluates `exportPenpot()` against the default Proposal D values. `site/app.js` declares `ROLES`, `PROPOSALS`, and `state` in strict mode, so use `vm.runInNewContext` with DOM stubs rather than `new Function`:

```bash
node -e "
const fs = require('fs');
const vm = require('vm');
const js = fs.readFileSync('site/app.js','utf8');
const ctx = {
  document: {
    documentElement: { style: { setProperty(){} }, setAttribute(){} },
    addEventListener(){},
    querySelector(){ return null; },
    querySelectorAll(){ return []; },
  },
  window: {
    matchMedia: () => ({ matches: false, addEventListener(){} }),
    addEventListener(){},
  },
  console,
  setTimeout, clearTimeout,
  require,
};
vm.createContext(ctx);
vm.runInContext(js, ctx);
ctx.loadProposal('D');
const out = ctx.exportPenpot();
fs.writeFileSync('/tmp/wana-penpot-playground.json', out);
console.log('wrote /tmp/wana-penpot-playground.json');
"
```

Expected output:

```
wrote /tmp/wana-penpot-playground.json
```

### Step 2: Compare with the generated file

```bash
python3 -c "
import json
with open('themes/penpot/wana-tokens.json') as f:
    gen = json.load(f)
with open('/tmp/wana-penpot-playground.json') as f:
    play = json.load(f)
# Compare relevant structural keys
assert gen['\$metadata'] == play['\$metadata'], 'metadata mismatch'
assert gen['Color/Light'] == play['Color/Light'], 'light colors mismatch'
assert gen['Color/Dark'] == play['Color/Dark'], 'dark colors mismatch'
assert gen['Global'] == play['Global'], 'global tokens mismatch'
print('OK: playground and generator outputs match for default Wana')
"
```

Expected output:

```
OK: playground and generator outputs match for default Wana
```

### Step 3: Commit generated file if not already committed

```bash
git add themes/penpot/wana-tokens.json
git commit -m "chore(themes): generate Penpot token file"
```

---

## Known limitations

- **`Global.shadow` uses light-mode colors for both themes.** Penpot's DTCG sets are either enabled or disabled per theme; there is no per-theme alias resolution like CSS custom properties. Therefore `shadow.default` and `shadow.focus` use the light `text`/`accent` colors even when the Dark theme is active. This matches the exported values but not the runtime CSS behavior in dark mode.
- **Downloaded filename includes the proposal slug.** The playground follows the existing export convention and emits `wana-tokens-<proposal>.penpot.json` (e.g., `wana-tokens-wana.penpot.json` for Proposal D). The committed canonical artifact is `themes/penpot/wana-tokens.json`.

## Self-review checklist

- [ ] Spec coverage: Penpot tab, full token set, light/dark themes, generator renderer, tests — all covered.
- [ ] Placeholder scan: no TBD/TODO/fill-in-details.
- [ ] Type consistency: token types (`color`, `fontFamily`, `fontSize`, `spacing`, `borderRadius`, `shadow`, `duration`, `cubicBezier`) match between playground and generator.
- [ ] File paths exact and verified against repo structure.

---

## Execution handoff

Plan complete and saved to `docs/superpowers/plans/2026-06-26-penpot-tokens-export.md`. Two execution options:

1. **Subagent-Driven (recommended)** — dispatch a fresh subagent per task, review between tasks, fast iteration.
2. **Inline Execution** — execute tasks in this session using `superpowers:executing-plans`, batch execution with checkpoints.

Which approach?
