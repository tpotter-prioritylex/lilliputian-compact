"""Rebuild Figure 4. Requires Python 3 and matplotlib. Run this file directly."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

# All layout coordinates are in typographic points, measured from the top left.
import os
# Writes into paper/figures. Set FIG_OUT to write somewhere else (for example to compare before overwriting).
OUT = Path(os.environ.get("FIG_OUT", Path(__file__).resolve().parent.parent / "paper" / "figures"))
_names = {f.name for f in font_manager.fontManager.ttflist}
FONT = "Arial" if "Arial" in _names else ("Liberation Sans" if "Liberation Sans" in _names else "DejaVu Sans")
INK, MUTED, GRID = "#1c2633", "#565d66", "#dfe3e7"
mpl.rcParams.update({
    "font.family": FONT, "font.size": 8, "axes.titlesize": 9,
    "axes.titleweight": "bold", "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.spines.bottom": False,
    "axes.edgecolor": GRID, "grid.color": GRID, "grid.linewidth": 0.5,
    "text.color": INK, "hatch.linewidth": 0.54, "pdf.fonttype": 42,
    "ps.fonttype": 42, "savefig.facecolor": "white", "savefig.bbox": None,
    "lines.solid_capstyle": "round", "lines.dash_capstyle": "butt",
    "lines.solid_joinstyle": "round", "axes.unicode_minus": False,
})


def page(width_inches, height_inches):
    global fig, W, H
    W, H = 72*width_inches, 72*height_inches
    fig = plt.figure(figsize=(width_inches, height_inches), dpi=300, facecolor="white")


def label(x, y, text, *, size=8, bold=False, color=INK, ha="left", gap=1.12, **kwargs):
    return fig.text(x/W, 1-y/H, text, fontsize=size, weight="bold" if bold else "normal",
                    color=color, va="center", ha=ha, linespacing=gap, zorder=20, **kwargs)


def rule(x0, x1, y, color=GRID, lw=0.6):
    fig.add_artist(Line2D([x0/W, x1/W], [1-y/H]*2, transform=fig.transFigure,
                          color=color, linewidth=lw, zorder=8, solid_capstyle="butt"))


def box(x, y, width, height, color, hatch=None):
    fig.add_artist(Rectangle((x/W, 1-(y+height)/H), width/W, height/H,
                             transform=fig.transFigure, facecolor=color, edgecolor="white",
                             linewidth=0, hatch=hatch, zorder=4))


def axes(x, y, w, h, xlim, ylim):
    ax = fig.add_axes([x/W, 1-(y+h)/H, w/W, h/H], xlim=xlim, ylim=ylim)
    ax.set_axis_off()
    return ax


def save():
    fig.canvas.draw()
    # Preserve the specified dimensions. Do not crop with bbox_inches="tight".
    fig.savefig(OUT/(NAME + ".png"), dpi=300)
    fig.savefig(OUT/(NAME + ".pdf"), format="pdf",
                metadata={"Title": TITLE, "CreationDate": None, "ModDate": None})
    (OUT/(NAME + "_caption.txt")).write_text(CAPTION, encoding="utf-8")
    plt.close(fig)


NAME = "fig4_over_time_v2"
CAPTION = "Figure 4. Share of AI contract documents with each buyer protection, by year. A counts each document once a year, using its latest version that year. B follows the six documents present every year from 2022 to 2026, so new documents cannot explain the rise. All six are Google or Microsoft documents. C splits the express promise not to train on customer data by the audience the terms address. Hollow markers mark years with fewer than five documents. Markers that share a value in the same year are set side by side. Model-coded, not attorney-verified. No document in any year lets a buyer check training inputs."
TITLE = "Share of AI contract documents with each buyer protection, by year"
YEARS = (2022, 2023, 2024, 2025, 2026)
# R9: 2023 row ranks versions by catalog_date (oa-service-20231114, oa-terms-20230314), per the Dec 18 source check.
# Columns are documents, AI-specific, buyer audit, training-input check, no training.
ALL = [(9, 0, 2, 0, 0), (19, 9, 2, 0, 4), (31, 14, 5, 0, 9),
       (29, 13, 3, 0, 7), (32, 15, 5, 0, 11)]
SAME = [(6, 0, 2, 0, 0), (6, 2, 2, 0, 1), (6, 3, 2, 0, 1),
        (6, 3, 2, 0, 1), (6, 4, 2, 0, 1)]
# Audience data: (documents, express promise not to train).
BUSINESS = [(5, 0), (9, 2), (16, 7), (13, 5), (12, 5)]
INDIVIDUAL = [(2, 0), (4, 0), (7, 1), (5, 0), (7, 0)]
BLUE, SKY, RED, DARK = "#1f5fbf", "#7fa8e0", "#c0392b", "#7b1c12"
TOP, BASE = 37.5, 176.5
DASH = (0, (3.0, 1.7))


def pct(rows, col):
    assert len(rows) == len(YEARS) and all(0 <= r[col] <= r[0] for r in rows)
    return [100*r[col]/r[0] for r in rows]


def print_data():
    print("FIGURE 4   |   Count / documents (percentage)")
    for name, rows in [("A  All documents", ALL), ("B  Same six", SAME)]:
        print(name)
        print("Year   AI-specific       Buyer audit       Input check       No training")
        for i, (yr, row) in enumerate(zip(YEARS, rows)):
            values = [f"{row[c]}/{row[0]} ({pct(rows,c)[i]:.3f}%)" for c in (1, 2, 3, 4)]
            print(f"{yr}   " + "".join(f"{s:<18}" for s in values).rstrip())
    print("C  Express promise not to train   |   * hollow marker (n < 5)")
    print("Year   Business          Individual")
    for i, yr in enumerate(YEARS):
        values = []
        for rows in (BUSINESS, INDIVIDUAL):
            den, num = rows[i]
            values.append(f"{num}/{den} ({pct(rows,1)[i]:.3f}%)" + ("*" if den < 5 else ""))
        print(f"{yr}   {values[0]:<18}{values[1]}")


def level(p):
    return BASE-(BASE-TOP)*p/100


def frame(left, right, counts, show_y=False):
    ax = axes(left, TOP, right-left, BASE-TOP, (2022, 2026), (0, 100))
    for y in (0, 25, 50, 75, 100):
        ax.axhline(y, lw=0.57, color=GRID, zorder=0, clip_on=False)
        if show_y:
            label(left-12, level(y), f"{y}%", ha="right")
    for i, year in enumerate(YEARS):
        x = left + i*(right-left)/4
        label(x, BASE+11, str(year), ha="center")
        label(x, BASE+21.3, "n="+str(counts[i]), color=MUTED, ha="center")
    return ax


def series(ax, yy, color, lw, *, dashed=False, square=False, audience=None, z=2, dx=None):
    # R11: markers that share a value in the same year are set side by side (dx, in years).
    xs = [yr + (dx or {}).get(yr, 0) for yr in YEARS]
    ax.plot(xs, yy, color=color, lw=lw, linestyle=DASH if dashed else "-",
            zorder=z, clip_on=False)
    for i, (yr, y) in enumerate(zip(YEARS, yy)):
        hollow = audience is not None and audience[i][0] < 5
        if hollow:
            size = 5.6
            face, edge, width = "white", color, 1.25
        else:
            size = 4.4 if square else 4.6
            face, edge, width = color, color, 0
        ax.plot(xs[i], y, lw=0, marker="s" if square else "o", ms=size, mfc=face,
                mec=edge, mew=width, zorder=z+5, clip_on=False)


D = 0.27  # side-by-side offset in years (about 6.5 pt)


def dodge(rows):
    """Offsets per series column so that equal values in one year sit side by side."""
    offs = {c: {} for c in (1, 2, 3, 4)}
    order = (4, 1, 2, 3)
    for i, yr in enumerate(YEARS):
        vals = {c: round(pct(rows, c)[i], 6) for c in order}
        for v in set(vals.values()):
            group = [c for c in order if vals[c] == v]
            if len(group) > 1:
                start = -D*(len(group)-1)/2
                for k, c in enumerate(group):
                    offs[c][yr] = start + k*D
    return offs


def protections(ax, rows):
    o = dodge(rows)
    series(ax, pct(rows, 4), SKY, 1.8, z=2, dx=o[4])
    series(ax, pct(rows, 1), BLUE, 2.4, z=3, dx=o[1])
    series(ax, pct(rows, 2), RED, 1.8, dashed=True, z=4, dx=o[2])
    series(ax, pct(rows, 3), DARK, 2.4, square=True, z=8, dx=o[3])


def draw():
    page(7.0, 2.9)
    label(6, 10, "A   All documents", size=9, bold=True)
    label(20, 22, "(each counted once a year)", size=9, bold=True)
    label(161, 10, "B   Same six documents, 2022 to 2026", size=9, bold=True)
    label(175, 22, "4 Google and 2 Microsoft documents", size=7.5, color=MUTED)
    label(341, 10, "C   Promise not to train, by audience", size=9, bold=True)
    label(355, 22, "n = Business / Individual", size=7.5, color=MUTED)
    ax_a = frame(40, 133, [r[0] for r in ALL], True)
    ax_b = frame(211, 310, [r[0] for r in SAME])
    ax_c = frame(340, 454, [f"{b[0]}/{i[0]}" for b,i in zip(BUSINESS, INDIVIDUAL)])
    protections(ax_a, ALL)
    protections(ax_b, SAME)
    for col, color, text, offset in [
        (1, BLUE, "AI-specific\npromise", -3.0),
        (4, SKY, "No training on\ncustomer data", 2.0),
        (2, RED, "Buyer may audit", 0),
        (3, DARK, "Check of training\ninputs 0%", -2.5),
    ]:
        label(140, level(pct(ALL, col)[-1])+offset, text, color=color, gap=1.05)
    cb, ci = {}, {}
    for i, yr in enumerate(YEARS):
        if pct(BUSINESS, 1)[i] == pct(INDIVIDUAL, 1)[i]:
            cb[yr], ci[yr] = -0.65*D, 0.65*D
    series(ax_c, pct(BUSINESS, 1), BLUE, 2.4, audience=BUSINESS, z=3, dx=cb)
    series(ax_c, pct(INDIVIDUAL, 1), RED, 1.8, dashed=True, audience=INDIVIDUAL, z=4, dx=ci)
    for rows, text, color in [(BUSINESS, "Business", BLUE), (INDIVIDUAL, "Individual", RED)]:
        label(461, level(pct(rows, 1)[-1]), text, color=color)
    save()


if __name__ == "__main__":
    print_data()
    draw()
