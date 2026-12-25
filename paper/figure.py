from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"serif","mathtext.fontset":"cm","pdf.fonttype":42,"font.size":11})
ink, rust = "#164569", "#a44117"
fig, ax = plt.subplots(figsize=(5.55,2.45),layout="constrained")
ax.plot([1,6,11],[13,8,13],lw=1.2,color=ink)
ax.axvline(6,ls=":",color="0.45")
for x in [1,3,4,7,9,11]:
    y=max(2+x,14-x)
    ax.plot(x,y,"D" if x in (4,7) else "o",color=rust if x in (4,7) else ink,ms=7)
ax.text(2.3,12.5,r"$14-x$",color=ink)
ax.text(8.3,12.3,r"$2+x$",color=ink)
ax.annotate(r"$(U,V)=(6,14)$",(4,10),xytext=(1,8.3),arrowprops=dict(arrowstyle="->",color=rust))
ax.annotate(r"$(2,16)$",(7,9),xytext=(8.5,8.4),arrowprops=dict(arrowstyle="->",color=rust))
ax.set(xlabel="Position $x$",ylabel="Earliest time",xticks=range(1,12),ylim=(7.5,13.6))
ax.spines[["top","right"]].set_visible(False)
fig.savefig(Path(__file__).with_name("figure.pdf"),metadata={"CreationDate":None})
plt.close(fig)
