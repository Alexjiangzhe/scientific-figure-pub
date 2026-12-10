# scientific-figure-pub

An Agent Skill for generating **Nature / Nature Neuroscience / Neuron**-grade multi-panel scientific figures and hybrid editable PowerPoint (`.pptx`) deliverables strictly from verified experimental data.

## What It Produces

For each figure (`FigX`), the workflow enforces a unified single-script pipeline (`build_figX.py`) that outputs:

1. **`FigX_complete.{png,pdf,svg}`** — `600 DPI` PNG plus editable-font vector PDF (`pdf.fonttype=42`) and SVG (`svg.fonttype="none"`) at exact journal widths (`89.0 mm` single-column or `183.0 mm` double-column).
2. **`panels/panel_*.{png,pdf,svg}`** — Transparent-background (`transparent=True`, `600 DPI`) standalone panels stripped of panel letters and top titles to avoid double-rendered ghost text in PowerPoint.
3. **`FigX_editable.pptx`** — Pure `#FFFFFF` slide matching physical figure dimensions, assembling transparent panel layers with borderless, fill-less native `Arial` textboxes and native PPTX vector brackets/arrows.
4. **`build_figX.py`** — Reproducible script with explicit `assert` checks against verified data files (CSV/JSON/NPZ) and shared styling via `scripts/pub_style.py`.
5. **Author-decision log (`待拍板清单.md` / `author_decisions.md`)** — Records exact data paths/branches and flags any caption-vs-data discrepancies for the author to resolve.

## Key Engineering Standards

- **Zero fabrication**: Inspect real data schemas first and assert core statistics before plotting.
- **100% pure white (`#FFFFFF`) canvas & transparent geometry**: No gray subplot backgrounds or filled 3D walls.
- **Strict ink hierarchy**: All text, axes, ticks, and callouts use `#141414` or `#595959` only; color is reserved for data encodings.
- **Anti-clipping & anti-wrapping guards**: Explicit margin buffers for standalone panels and `+8–16 mm` width buffers for native PPTX `Arial` textboxes.
- **Mandatory dual visual QA**: Inspect both `FigX_complete.png` and every rendered slide of `FigX_editable.pptx` (via `scripts/render_pptx_slides.py`).
- **Configurable remote delegation**: Supports delegating plotting to a remote coding agent with dynamically chosen model and reasoning/thinking level (never hardcoded).

## Repository Structure

```text
scientific-figure-pub/
├── SKILL.md                                 # Agent skill entry point & workflow rules
├── references/
│   └── design_spec_and_pitfalls.md          # Visual iron laws, HEX palette, layout formulas
├── resources/
│   └── prompt_template_v2.md                # Fill-in-the-blank prompt template (Chinese)
├── scripts/
│   ├── pub_style.py                         # Shared Matplotlib + python-pptx styling helpers
│   └── render_pptx_slides.py                # Multi-slide PPTX -> 2200 px PNG renderer (macOS qlmanage)
├── LICENSE
└── README.md
```

## Installation as an Agent Skill

Clone into your agent's global or project skills directory, for example:

```bash
# Antigravity / Gemini config skills
git clone https://github.com/Alexjiangzhe/scientific-figure-pub.git ~/.gemini/config/skills/scientific-figure-pub

# Or generic ~/.agents/skills
git clone https://github.com/Alexjiangzhe/scientific-figure-pub.git ~/.agents/skills/scientific-figure-pub
```

## Python Dependencies

```bash
pip install matplotlib numpy python-pptx
```

> **Note:** `scripts/render_pptx_slides.py` uses macOS `qlmanage` to render PPTX slides to PNG for visual QA. On Linux/Windows, you can substitute LibreOffice (`soffice --headless --convert-to pdf`) + `pdftoppm`.

## License

MIT License. See [LICENSE](./LICENSE).
