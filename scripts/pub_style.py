# -*- coding: utf-8 -*-
"""
Shared publication-grade plotting & PPTX helper module
(Nature / Nature Neuroscience / Neuron standard).

Strictly enforces:
- 100% pure white (#FFFFFF) backgrounds everywhere
- Exact HEX color palette (Scheme I)
- Arial typography + TrueType font embedding (pdf.fonttype=42, svg.fonttype='none')
- Outward ticks, top/right spines hidden, white-halo foreground scatter
"""

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from pptx.util import Mm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

MM = 1.0 / 25.4
W_SINGLE_MM = 89.0
W_DOUBLE_MM = 183.0
DPI_PUB = 600

# Exact HEX Palette (Scheme I)
PALETTE = {
    # Experimental conditions
    "D": "#2B7BBA",            # Condition 1 (Cerulean Blue)
    "Dist": "#2A9D8F",         # Condition 2 (Emerald Teal)
    "I": "#E04F3E",            # Condition 3 (Coral Vermilion)
    "Blank": "#6A3D9A",        # Focus condition (Royal Purple)
    "Natural": "#D99B26",      # Baseline / reference condition (Warm Ochre Gold)
    "Held": "#1A1A1A",         # Positive control / held-out reference (Charcoal)

    # Modalities & parcellations / atlases
    "Aud": "#2B7BBA",          # Modality A (Cerulean Blue)
    "Vis": "#6A3D9A",          # Modality B (Royal Purple)
    "14_networks": "#141414",  # Primary network / atlas
    "AAL": "#3B5B7C",          # Secondary atlas (Slate Blue)
    "ICN": "#5F7D8C",          # Tertiary atlas (Muted Steel)

    # 3D curved manifold & TDA VR complex
    "SurfLo": "#BCE1F7",
    "SurfHi": "#DCF0FC",
    "Grid": "#222222",
    "VR_Ball": "#9CCBEA",
    "VR_Rim": "#6BAED6",
    "VR_Edge": "#E04F3E",
    "VR_Tri": "#F3C26B",

    # Typography & reference lines
    "Ink": "#141414",
    "Mid": "#595959",
    "Zero": "#7F7F7F",
    "Light": "#CCCCCC",
    "Muted": "#8C8C8C",
    "EqBand": "#F2EDF7",
    "White": "#FFFFFF",
}

FS_LETTER = 11.5
FS_TITLE = 8.2
FS_AXIS = 8.0
FS_TICK = 7.1
FS_SMALL = 6.5

LW_SPINE = 0.70
LW_TICK = 0.70
LW_REF = 0.70
LW_ERR = 1.10
LW_CI90 = 2.30
LW_CI95 = 0.75


def apply_pub_style():
    """Apply top-tier journal matplotlib rcParams."""
    mpl.rcParams.update({
        "figure.facecolor": PALETTE["White"],
        "axes.facecolor": PALETTE["White"],
        "savefig.facecolor": PALETTE["White"],
        "savefig.edgecolor": "none",

        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "mathtext.fontset": "stixsans",
        "font.size": FS_TICK,
        "axes.titlesize": FS_TITLE,
        "axes.titleweight": "normal",
        "axes.labelsize": FS_AXIS,
        "axes.labelweight": "normal",
        "xtick.labelsize": FS_TICK,
        "ytick.labelsize": FS_TICK,
        "legend.fontsize": 6.8,
        "figure.titlesize": FS_LETTER,

        "text.color": PALETTE["Ink"],
        "axes.labelcolor": PALETTE["Ink"],
        "axes.edgecolor": PALETTE["Ink"],
        "xtick.color": PALETTE["Ink"],
        "ytick.color": PALETTE["Ink"],

        "axes.linewidth": LW_SPINE,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.width": LW_TICK,
        "ytick.major.width": LW_TICK,
        "xtick.major.size": 2.8,
        "ytick.major.size": 2.8,
        "xtick.major.pad": 2.4,
        "ytick.major.pad": 2.4,

        "lines.linewidth": 0.85,
        "errorbar.capsize": 0,
        "legend.frameon": False,

        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })


def despine(ax, top=True, right=True, left=False, bottom=False):
    for side, hide in [("top", top), ("right", right), ("left", left), ("bottom", bottom)]:
        ax.spines[side].set_visible(not hide)
    if left:
        ax.tick_params(axis="y", length=0)
    if bottom:
        ax.tick_params(axis="x", length=0)


def mm_box(x_mm, y_mm, w_mm, h_mm, fig_w, fig_h):
    return [x_mm / fig_w, y_mm / fig_h, w_mm / fig_w, h_mm / fig_h]


def add_panel_letter(fig, x_fig, y_fig, letter):
    return fig.text(
        x_fig, y_fig, letter,
        fontsize=FS_LETTER, fontweight="bold",
        color=PALETTE["Ink"], ha="left", va="top", fontfamily="Arial"
    )


def halo_scatter(ax, x, y, color, s=10, alpha=0.45, marker="o",
                 edgecolor="#FFFFFF", lw=0.40, zorder=2, **kwargs):
    return ax.scatter(
        x, y, s=s, c=color, alpha=alpha, marker=marker,
        edgecolors=edgecolor, linewidths=lw, zorder=zorder, **kwargs
    )


def plot_mean_err(ax, x, y, err_low, err_high, color="#141414",
                  horizontal=True, marker="o", ms=4.2, filled=True,
                  lw=LW_ERR, mew=0.60, zorder=5):
    if horizontal:
        ax.plot([x - err_low, x + err_high], [y, y],
                color=color, lw=lw, solid_capstyle="butt", zorder=zorder - 1)
    else:
        ax.plot([x, x], [y - err_low, y + err_high],
                color=color, lw=lw, solid_capstyle="butt", zorder=zorder - 1)
    if filled:
        ax.plot(x, y, marker=marker, markersize=ms, markerfacecolor=color,
                markeredgecolor=PALETTE["White"], markeredgewidth=mew,
                linestyle="none", zorder=zorder)
    else:
        ax.plot(x, y, marker=marker, markersize=ms, markerfacecolor=PALETTE["White"],
                markeredgecolor=color, markeredgewidth=max(mew, 0.95),
                linestyle="none", zorder=zorder)


def jitter_1d(values, scale=0.14, seed=42, nbins=18):
    rng = np.random.default_rng(seed)
    v = np.asarray(values, dtype=float)
    if len(v) == 0:
        return np.array([])
    vmin, vmax = np.min(v), np.max(v)
    if vmax <= vmin:
        return rng.uniform(-scale, scale, size=len(v))
    bins = np.linspace(vmin, vmax, nbins + 1)
    idx = np.clip(np.digitize(v, bins) - 1, 0, nbins - 1)
    counts = np.bincount(idx, minlength=nbins)
    max_c = max(counts.max(), 1)
    weights = 0.35 + 0.65 * (counts[idx] / max_c)
    return rng.uniform(-scale, scale, size=len(v)) * weights


def boot_ci(values, n_boot=5000, seed=42):
    rng = np.random.default_rng(seed)
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    b = rng.choice(v, size=(n_boot, len(v)), replace=True).mean(axis=1)
    return float(v.mean()), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))


# ---------------- PPTX Native Helpers ----------------

def hex_to_rgb(hex_str):
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def set_white_slide_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(PALETTE["White"])


def add_native_textbox(slide, x_mm, y_mm, w_mm, h_mm, text,
                       font_size=8.0, bold=False, italic=False,
                       color_hex="#141414", align=PP_ALIGN.LEFT,
                       v_anchor=MSO_ANCHOR.MIDDLE):
    tb = slide.shapes.add_textbox(Mm(x_mm), Mm(y_mm), Mm(w_mm), Mm(h_mm))
    tb.fill.background()
    tb.line.fill.background()
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Mm(0.0)
    tf.margin_right = Mm(0.0)
    tf.margin_top = Mm(0.0)
    tf.margin_bottom = Mm(0.0)
    tf.vertical_anchor = v_anchor
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = "Arial"
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = hex_to_rgb(color_hex)
    return tb


def add_outlined_rect(slide, x_mm, y_mm, w_mm, h_mm, border_hex="#141414", lw_pt=0.70, fill_hex=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Mm(x_mm), Mm(y_mm), Mm(w_mm), Mm(h_mm))
    if fill_hex is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = hex_to_rgb(fill_hex)
    if border_hex is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = hex_to_rgb(border_hex)
        shp.line.width = Pt(lw_pt)
    return shp


def add_line(slide, x1_mm, y1_mm, x2_mm, y2_mm, color_hex="#141414", lw_pt=0.70):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Mm(x1_mm), Mm(y1_mm), Mm(x2_mm), Mm(y2_mm))
    conn.line.color.rgb = hex_to_rgb(color_hex)
    conn.line.width = Pt(lw_pt)
    return conn
