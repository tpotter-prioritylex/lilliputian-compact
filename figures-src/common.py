import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams["font.family"]="Inter"
rcParams["font.size"]=9
BLUE="#257de0"; BLUE_D="#1a5aa8"; RED="#ec4647"; RED_D="#b8282a"; GREY="#8a8a8a"; INK="#222222"; INK2="#555555"
# heat cell colours: goodness g in [0,1]
def cell(g):
    if g is None: return "#efefef"
    if g>=0.75: return "#6fa8ec"
    if g>=0.55: return "#c4dcf8"
    if g>0.45: return "#efefef"
    if g>0.25: return "#f8c9c9"
    return "#ef7b7c"
def header(fig, title, sub, take):
    H=fig.get_figheight(); f=lambda inch: 1-inch/H
    band=0.78 if take else 0.55
    fig.patches.append(matplotlib.patches.Rectangle((0,f(band)),1,band/H,transform=fig.transFigure,color="#f0f0f0",zorder=-1))
    fig.text(0.02,f(0.20),title,weight="bold",size=12.5,color=INK,va="center")
    fig.text(0.02,f(0.42),sub,size=9,color=INK2,va="center")
    if take: fig.text(0.02,f(0.62),take,size=9.5,weight="bold",color=RED_D,va="center")
    return f(band)  # bottom of band, figure fraction
OUT=os.environ.get("FIG_OUT", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "paper", "figures")) + "/"
