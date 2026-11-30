"""Render cumulative startup p95 from unchanged historical trial rows."""
import csv
from math import ceil
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data/startup.csv").open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))
metrics = [
    ("Create returned", "create_ms"),
    ("Echo completed", "exec_ready_ms"),
    ("Python completed\n(after echo)", "first_code_run_ms"),
]
bg, fg, muted = "#0b121a", "#eff5fa", "#adc0cc"
fig, ax = plt.subplots(figsize=(12, 7.2), facecolor=bg)
ax.set_facecolor(bg)
for shift, runtime, label, color in [
    (-0.18, "gvisor", "Docker + gVisor", "#61e8b6"),
    (0.18, "kata", "Docker + Kata", "#67bcff"),
]:
    for i, (_, key) in enumerate(metrics):
        values = sorted(float(row[key]) for row in rows if row["runtime"] == runtime)
        value = values[ceil(len(values) * .95) - 1]
        ax.barh(i + shift, value, height=.28, color=color, label=label if i == 0 else None)
        ax.text(value + 90, i + shift, f"{value:,.0f} ms", va="center", color=fg, fontsize=11, weight="bold")
ax.set_yticks(range(3), [name for name, _ in metrics], color=fg, fontsize=12)
ax.invert_yaxis()
ax.set_xlim(0, 8250)
ax.set_xlabel("Cumulative p95 from start of creation (ms)", color=fg, labelpad=12)
ax.tick_params(axis="x", colors=muted)
ax.tick_params(axis="y", length=0, pad=12)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.xaxis.grid(True, color="#263846", alpha=.6)
ax.set_axisbelow(True)
ax.legend(loc="lower right", bbox_to_anchor=(1, 1.03), ncol=2, frameon=False, labelcolor=fg, fontsize=10)
fig.text(.05,.945,"TOKENONAUT / RESEARCH",color="#61e8b6",fontsize=11,weight="bold")
fig.text(.05,.885,"What does your startup timer measure?",color=fg,fontsize=23,weight="bold")
fig.text(.05,.837,"Three endpoints from one starting clock. Historical data; no new runtime run.",color=muted,fontsize=11)
fig.subplots_adjust(left=.23,right=.96,top=.76,bottom=.27)
fig.text(.05,.165,"24 Oct 2026 archive | Ryzen 7 9800X3D / WSL2 | 50 trials per runtime",color=fg,fontsize=10)
fig.text(.05,.122,"Local images; OS page cache retained; requested 1 vCPU / 512 MiB. Nearest-rank p95.",color=muted,fontsize=9)
fig.text(.05,.079,"Runtime versions and original raw logs are missing. Data: data/startup.csv",color=muted,fontsize=9)
fig.text(.05,.036,"These profiles do not establish a current product ranking or security comparison.",color=muted,fontsize=9)
fig.savefig(ROOT / "assets/startup.png",dpi=160,facecolor=bg)
plt.close(fig)
