---
name: scientific-figure-pub
description: >-
  Generates Nature, Nature Neuroscience, and Neuron-grade multi-panel scientific
  figures and hybrid editable PowerPoint deliverables from verified experimental
  data. Use when the user asks to plot, redesign, polish, or assemble
  publication-quality figures, composite scientific panels, or editable figure
  PPTXs (or mentions pub_style, 顶刊画图, 科研作图, 科研配图, Nature风格图,
  或可编辑PPTX).
---

# Scientific Figure Publication Workflow (Nature / Nat Neurosci / Neuron)

Create publication-ready composite figures (`Fig*_complete.{png,pdf,svg}`), transparent standalone panels (`panels/panel_*.{png,pdf,svg}`), hybrid editable PowerPoint slides (`Fig*_editable.pptx`), reproducible Python scripts (`code/build_fig*.py` or `代码/build_fig*.py`), and explicit author-decision logs (`author_decisions.md` / `待拍板清单.md`) strictly from verified data files.

## Required Deliverables per Figure

Inside the target figure folder (e.g. `<out_dir>/FigX/`):
1. `FigX_complete.{png,pdf,svg}` — `600 DPI` PNG + editable-font vector PDF (`pdf.fonttype=42`) and SVG (`svg.fonttype="none"`), exact journal physical width (`183.0 mm` double-column or `89.0 mm` single-column).
2. `panels/panel_*.{png,pdf,svg}` — Transparent-background (`transparent=True`, `600 DPI`) individual panels **stripped of panel letters (`a–g`) and main top titles** so PPTX never exhibits ghosted double-rendered text.
3. `FigX_editable.pptx` — Pure `#FFFFFF` slide background matching `FigX_complete` dimensions (`Mm(...)`), assembling transparent `panel_*.png` layers with borderless, fill-less native `Arial` textboxes (`fill.background()`, `line.fill.background()`) and native PPTX vector brackets/arrows where helpful.
4. `build_figX.py` — Single self-contained script importing [scripts/pub_style.py](./scripts/pub_style.py) (copy `pub_style.py` into the shared drawing root if absent).
5. `待拍板清单.md` (or `author_decisions.md`) — Documents exact verified data paths/branches used plus any caption-vs-data conflicts, optional baseline rows, or supplementary figure numbering gaps left for the author to decide.

## Execution Workflow

1. **Inspect & Assert Real Data First (Zero Fabrication)**
   - Run **one short synchronous Python inspection command** to print exact column names, condition labels, and branch statistics from the project's CSV/JSON/NPZ outputs. Never launch slow recursive background searches.
   - Write explicit `assert` checks inside `load_*()` functions against manuscript/table target values and print summary metrics to stdout during build.

2. **Initialize Shared Styling**
   - Ensure `pub_style.py` exists in the figure output root (copy from [scripts/pub_style.py](./scripts/pub_style.py) if missing).
   - Consult [references/design_spec_and_pitfalls.md](./references/design_spec_and_pitfalls.md) for the exact `#FFFFFF` transparency rules, Scheme I HEX palette, typography limits (`#141414` / `#595959` only), figure archetypes, and anti-clipping / anti-wrapping formulas.

3. **Build Unified Single-Script Pipeline (`build_figX.py`)**
   - Parameterize drawing helpers with `include_top_titles=True/False` so `build_complete_figure()` and `save_standalone_panels()` share identical axes geometry and statistics.
   - Guard standalone `panels/*.png` margins (`>= 3–5 mm` left padding for Y-tick labels, `>= 4–6 mm` right padding for CI readouts/legends/xlabels) and widen PPTX single-line centered textboxes by **`+8 to +16 mm`** beyond axis width (`tf.margin_* = Mm(0)`) to prevent `Arial` auto-wrapping.
   - Scan script strings/labels for forbidden draft/internal tokens (e.g., raw script IDs, `uncorrected`, `(not debiased)`, `exploratory`, internal section/table tags, colored annotation text, etc.).

4. **Mandatory Dual Visual QA Loop (`Complete PNG` + Rendered `PPTX`)**
   - Run `python3 build_figX.py` and confirm `exit 0` and printed assertion metrics.
   - Render **every slide** of `FigX_editable.pptx` using [scripts/render_pptx_slides.py](./scripts/render_pptx_slides.py):
     ```bash
     python3 <skill_dir>/scripts/render_pptx_slides.py FigX_editable.pptx /tmp/pptx_preview
     ```
   - Visually inspect (`read_file` / image viewer) **both** `FigX_complete.png` **and** every rendered PPTX slide PNG (limit to 2–4 images per turn). Check for any 1 mm edge clipping, PPTX line-wrap collisions, overlapping dots/text, gray fills, or missing-glyph boxes (`□`). Fix code, re-run, and re-inspect until clean.

5. **Record Author Decisions (`待拍板清单.md`)**
   - Never silently resolve manuscript discrepancies (e.g., caption saying single-atlas while panel plots 3 atlases, optional reference rows, moved SI panels). Present verified facts + "current default vs. alternative" clearly in `待拍板清单.md`.

## Remote Sub-Agent Delegation (Optional: Configurable Remote Model)

When delegating figure generation to a remote coding agent or CLI runner:
- **Never hardcode a single model.** Select the model and reasoning/thinking level dynamically via CLI flags (e.g., `--model` and `--thinking`) based on user instruction or task complexity, with automatic fallback on rate limits (HTTP 429).
- Adapt [resources/prompt_template_v2.md](./resources/prompt_template_v2.md) with exact verified file paths, schema hints, and numeric `assert` targets upfront.
- Explicitly prohibit slow background searches inside remote agent prompts.
- Treat remote agent output as a draft until the main controller independently runs/audits `build_figX.py`, renders `FigX_editable.pptx` with `render_pptx_slides.py`, visually inspects both PNGs, and confirms `待拍板清单.md` is complete.
