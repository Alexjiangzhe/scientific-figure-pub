# Design Specification & Production Pitfall Reference

## 1. Visual Iron Laws (Non-Negotiable)

1. **100% Pure White (`#FFFFFF`) Canvas & Transparent Geometry**
   - Figure, Axes, and PPTX Slide backgrounds must be `#FFFFFF`.
   - Zero light-gray/light-blue background fills on subplots, flowchart cards, 3D bounding-box walls, convex hulls, support ellipses, or tangent planes. Always set `facecolor="none"` with clean thin solid or dashed outlines.
   - PPTX textboxes must be borderless and transparent (`fill.background()`, `line.fill.background()`).

2. **Minimalist Journal Hierarchy & Forbidden Draft Artifacts**
   - Top-left panel letters: **only** lowercase bold `a`, `b`, `c`... (`Arial Bold, 11.5 pt, #141414`). Never append long sentence banners next to the panel letter.
   - Subplot/modality subtitles: 1–4 words (`Arial Regular, 8.0–8.2 pt, fontweight="normal"`).
   - Never expose internal manuscript/code strings (e.g., `Sec 2.2`, raw script IDs, `cond_a_v2`, `uncorrected`, `exploratory`, `(not debiased)`, internal table tags, or style-reference notes). Use clean, human-readable publication terms.
   - Keep X-tick labels clean condition/metric names; place stats (`* p = .021`, ORs, etc.) above data/brackets or in an aligned numeric column.

3. **Typography Color & Halo Protection**
   - **All text, spines, ticks, arrows, and callout numbers** must use only `#141414` (`Ink`) or `#595959` (`Mid`). Color belongs exclusively to data markers, lines, bars, error bars, and legend swatches—never colored explanatory paragraphs.
   - Never draw big colored dashed highlight rings in the middle of plots; use clean `#141414` small text in whitespace + thin black arrow (`lw=0.70–0.75, arrowstyle="->"`).
   - Foreground scatter points and mean dots get white halos (`edgecolor="#FFFFFF", lw=0.35–0.80`).
   - Text overlapping reference lines or dense plots gets `HALO_BBOX = dict(facecolor="#FFFFFF", edgecolor="none", pad=0.45, alpha=0.88)`.

4. **Font & Math Hygiene**
   - Set `pdf.fonttype=42`, `ps.fonttype=42`, `svg.fonttype="none"`, `font.sans-serif=["Arial", "Helvetica", "DejaVu Sans"]`, and `mpl.rcParams["mathtext.default"] = "regular"`.
   - Use mathtext `$7.9\times 10^{-11}$` instead of literal `^` or Unicode superscript gaps.
   - **Avoid Unicode glyphs missing in macOS Arial** (for example `∈`, which renders as `□`! Replace with `= a–b` or `in [a, b]`).

---

## 2. Exact HEX Palette (`Scheme I`)

| Condition / Role | Key | HEX | Usage |
| :--- | :--- | :--- | :--- |
| Condition 1 / Modality A | `D` / `Aud` | `#2B7BBA` | Cerulean Blue |
| Condition 2 | `Dist` | `#2A9D8F` | Emerald Teal |
| Condition 3 / 1-simplex | `I` / `VR_Edge` | `#E04F3E` | Coral Vermilion |
| Focus Condition / Modality B | `Blank` / `Vis` | `#6A3D9A` | Royal Purple |
| Baseline / Reference | `Natural` | `#D99B26` | Warm Ochre Gold |
| Positive Control | `Held` | `#1A1A1A` | Pure Charcoal |
| Atlases / Parcellations | `14_networks` / `AAL` / `ICN` | `#141414` / `#3B5B7C` / `#5F7D8C` | Charcoal / Slate Blue / Muted Steel |
| 3D Manifold Surface | `SurfLo` / `SurfHi` / `Grid` | `#BCE1F7` / `#DCF0FC` / `#222222` | Light Cerulean sheet + wireframe |
| TDA VR Complex | `VR_Ball` / `VR_Rim` / `VR_Tri` | `#9CCBEA` / `#6BAED6` / `#F3C26B` | Soft blue ε-ball + amber 2-simplex |
| Typography & Guides | `Ink` / `Mid` / `Zero` / `Light` | `#141414` / `#595959` / `#7F7F7F` / `#CCCCCC` | Main ink / secondary / dashed zero / divider |

---

## 3. Battle-Tested Layout & Engineering Formulas

1. **Standalone Panel Margin Guard (`panels/panel_*.png`)**
   - `FigX_complete` looks fine across the full `183 mm` sheet, whereas cropped `panels/panel_*.png` will clip labels touching its canvas edge!
   - Always reserve `>= 3–5 mm` outside leftmost Y-tick labels (especially multi-word model names like `Baseline + strategy mix (M1)` or `Group A (n = 66)`) and `>= 4–6 mm` on the right/bottom for long CI readouts, `2-simplex` legends, or wide `xlabel`s like `(95% bootstrap CI)`.

2. **PPTX Native Textbox Anti-Wrap Rule**
   - `Arial` in PowerPoint/QuickLook renders slightly wider than Matplotlib's tight text extent.
   - Always set `tf.margin_* = Mm(0.0)` and give single-line centered PPTX headers and axis labels **`+8 to +16 mm` extra width** beyond the underlying plot width (`x_left = ax_center - (w + 14) / 2`) so a trailing `(%)`, `1)`, or label suffix never wraps onto line 2 and collides with data or footnotes.

3. **Outlier & Clip-Count Markers in Forest / Jitter Plots**
   - Clip scatter points inside `[0.44 * L_min, 0.48 * L_max]` (for symmetric/asymmetric horizontal evidence plots) or within visual `y_clip` limits so outliers never squash the main distribution.
   - Place left-clip markers `◄` at `L_min + 0.060 * span` and count text at `L_min + 0.100 * span` (with `HALO_BBOX`)—**never** at `L_min + 0.015 * span`, which overlaps the left axis spine!
   - Place vertical clip markers `▲ +N` / `▼ N` cleanly outside `[clip_lo, clip_hi]` inside dedicated top/bottom margin padding (`ylim`).

4. **Lightweight 3D Wireframes**
   - For curved manifolds, tangent planes, or geometric pyramids, implement a crisp orthographic camera projection (`elev_deg, azim_deg`) + painter's algorithm instead of heavy `Axes3D` polygons. Ensure crisp 0.55–0.95 pt lines, hollow foot-of-perpendicular circles, and `HALO_BBOX` on symbols like `√δ`.

5. **Four Standard Figure Archetypes**
   - **3D Manifold + Marginal Height Wing**: Clean $x_1, x_2, x_3$ axes, 7×7 grid sheet (`#BCE1F7 -> #DCF0FC`), unfilled dashed reference triangle, solid lollipop + translucent CI cylinder to hollow foot, horizontal dashed links to right marginal KDE wing.
   - **Group Support / Ternary & Paired Geometry**: Despined axes, soft translucent bars (`alpha=0.18–0.22`) or paired gray lines (`#CCCCCC`, `lw=0.35–0.5`) behind white-halo dots, black 95% CI bars.
   - **TDA VR Complex & Persistence / Delta Homology**: Strict layer z-order (`VR_Ball alpha=0.32` -> `VR_Tri alpha=0.46` -> `VR_Edge lw=0.75` -> white-halo 0-simplex dots -> black outer ring on bridge nodes).
   - **Forest / Log-OR / Scale Profile / Scatter**: `#7F7F7F` dashed baseline (`0`, `1`, or `OR = 1`), filled vs. open significance encoding, OLS + 95% shaded CI band (`alpha=0.15`), `#141414` stat readout in whitespace clear of scatter points.
