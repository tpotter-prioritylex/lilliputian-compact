"""Rebuild Table 3. Requires Python 3 and matplotlib. Run this file directly."""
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

from functools import lru_cache
from matplotlib.textpath import TextToPath
from matplotlib.font_manager import FontProperties

NAME = "table3_consumer_halt"
CAPTION = "Table 3. Current US consumer terms of each provider and whether they leave a court open. *Share of all 48 US consumer versions, 2020 to 2026. Blue leaves a court open to the consumer, red blocks or limits it, grey means not addressed or not needed. Model-coded with every answer tied to a quoted line, not attorney-verified."
TITLE = "Can a consumer get into court?"
HEADERS = ["Term","Anthropic","Google","Microsoft","OpenAI","xAI","% of versions*"]
ROWS = [
    ["Arbitration required","No [B]","No [B]","Yes [R]","Yes [R]","No, Texas courts since June 2025 [B]","52%"],
    ["Injunctions an arbitrator may grant","Not needed [G]","Not needed [G]","Only for the one user [R]","Only for the one user [R]","None, arbitration is a fallback only [G]","42% limited to the user"],
    ["Public injunctive relief","Not addressed [G]","Not addressed [G]","Barred unless a court voids the bar [R]","Goes to court after arbitration ends [R]","Not addressed [G]","8% to court after arbitration, 29% only if the bar is voided"],
    ["Opt-out window","Not needed [G]","Not needed [G]","None [R]","30 days from sign-up or an update [B]","Not needed now [G]","23%"],
    ["Class or group case waiver","None [B]","None [B]","Yes [R]","Yes [R]","Yes, also in court [R]","71%"],
    ["Batching of many similar claims","Not needed [G]","Not needed [G]","Batches of 50 once 25 are filed [R]","Batches of 50 once 25 are filed [R]","Not needed [G]","38%"],
    ["Can one person sue for everyone?","Court open, scope untested [B]","Court open, scope untested [B]","Only if a court voids the bar [R]","Only after arbitration [R]","Court open, no group case [R]","29% open with no class waiver"],
]
COLORS = {"B": "#dce8f7", "R": "#f6d5d2", "G": "#eeeeee"}
CELL_PT = 7.5
WIDTHS = (86, 60, 60, 70, 70, 68, 80)
LEFT = 5
METRICS = TextToPath()


@lru_cache(maxsize=None)
def width(s, bold):
    font = FontProperties(family=FONT, weight="bold" if bold else "normal", size=CELL_PT)
    return METRICS.get_text_width_height_descent(s, font, ismath=False)[0]


def wrap(s, available, bold):
    """Minimize the number of lines, then balance their lengths."""
    words = s.split()
    @lru_cache(maxsize=None)
    def best(i):
        if i == len(words):
            return (0, 0, ())
        options = []
        for j in range(i+1, len(words)+1):
            line = " ".join(words[i:j])
            slack = available-width(line, bold)
            if slack < 0:
                break
            n, cost, suffix = best(j)
            options.append((n+1, cost+slack**2, (line,)+suffix))
        assert options, ("Word too wide for its cell", words[i])
        return min(options)
    return "\n".join(best(0)[2])


def print_data():
    print("TABLE 3   |   Consumer terms and US version counts")
    print("B = blue, R = red, G = grey")
    for row in ROWS:
        print("\n" + row[0])
        for provider, entry in zip(HEADERS[1:-1], row[1:-1]):
            print(f"  {provider:<11} {entry}")
        print(f"  {HEADERS[-1]}    {row[-1]}")


def draw():
    assert len(ROWS) == 7 and sum(WIDTHS)+2*LEFT == 504
    cells = []
    for ri,row in enumerate([HEADERS]+ROWS):
        assert len(row) == len(WIDTHS)
        body = []
        for ci,(s,w) in enumerate(zip(row,WIDTHS)):
            fill = None
            if ri and 1 <= ci <= 5:
                assert s[-4:] in (" [B]", " [R]", " [G]")
                fill = COLORS[s[-2]]
                s = s[:-4]
            bold = (ri == 0) or (ri == len(ROWS) and ci == 0)
            txt = wrap(s, w - (6 if ci == 0 else 7), bold)
            body.append((txt, bold, fill))
        cells.append(body)
    # A short header and content-driven body rows leave room on all four sides.
    heights = [max(2, max(t.count("\n")+1 for t,_,_ in row))*8.55 +
               (7.0 if ri == 0 else 9.0) for ri,row in enumerate(cells)]
    header_top = 19
    h = header_top+sum(heights)+5
    page(7.0, round(h*300/72)/300)
    label(LEFT+1, 10, TITLE, size=9, bold=True)
    y = header_top
    bounds = []
    for ri,(row,ht) in enumerate(zip(cells,heights)):
        x = LEFT
        for ci,((s,bold,fill),w) in enumerate(zip(row,WIDTHS)):
            if fill:
                box(x+0.6, y+0.6, w-1.2, ht-1.2, fill)
            anchor, pos = ("left", x+1.3) if ci == 0 else ("center", x+w/2)
            txt = label(pos, y+ht/2, s, size=CELL_PT, bold=bold, ha=anchor, gap=1.12)
            bounds.append((txt,x,y,w,ht))
            x += w
        y += ht
        if ri == 0:
            rule(LEFT, W-LEFT, y, INK, 0.95)
        elif ri < len(ROWS):
            rule(LEFT, LEFT+WIDTHS[0]-1, y, GRID, 0.55)
            rule(W-LEFT-WIDTHS[-1]+1, W-LEFT, y, GRID, 0.55)
        else:
            rule(LEFT, W-LEFT, y, "#a9afb8", 0.55)
    fig.canvas.draw()
    scale = 72/fig.dpi
    for txt,x,y,w,ht in bounds:
        b = txt.get_window_extent(fig.canvas.get_renderer())
        gap = min(b.x0*scale-x, x+w-b.x1*scale, H-b.y1*scale-y, y+ht-H+b.y0*scale)
        assert gap > 1, ("Text too close to its cell edge", txt.get_text(), gap)
    save()


if __name__ == "__main__":
    print_data()
    draw()
