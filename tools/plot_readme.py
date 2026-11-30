"""Render README figures from the public atlas and workstation CSVs (Matplotlib)."""

import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FixedLocator, NullLocator

from catalog_data import ATLAS_OUTCOMES

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SANS = ROOT / "pages" / "Inter-Variable.ttf"
MONO = ROOT / "pages" / "IBMPlexMono-Regular.ttf"

# Tokenonaut design kit 1.2.0, core color tokens 1.0.0.
LIGHT = dict(bg="#F4F7F3", text="#10231E", muted="#4B6259", accent="#006B4B", line="#CBD6D0")
DARK = dict(bg="#090E12", text="#EFF3EE", muted="#B5C3C1", accent="#80FAC2", line="#364240")


def font(size, mono=False):
    return FontProperties(fname=MONO if mono else SANS, size=size)


def frame(theme, height, provenance, title, subtitle):
    fig = plt.figure(figsize=(8, height), facecolor=theme["bg"])
    fig.text(.055, .946, provenance, fontproperties=font(12, True), color=theme["accent"])
    fig.text(.055, .850, title, fontproperties=font(27), color=theme["text"])
    fig.text(.055, .787, subtitle, fontproperties=font(13), color=theme["muted"])
    return fig


def rows_axis(fig, theme, names, bounds):
    ax = fig.add_axes(bounds, facecolor=theme["bg"])
    ax.set_ylim(len(names) - .5, -.5)
    ax.set_yticks(range(len(names)), labels=[])
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for y, name in enumerate(names):
        fig.text(.055, bounds[1] + bounds[3] * (1 - (y + .5) / len(names)),
                 name, va="center", fontproperties=font(14), color=theme["text"])
    return ax


def values_column(fig, ax, theme, values):
    for y, value in enumerate(values):
        position = fig.transFigure.inverted().transform(ax.transData.transform((1, y)))
        fig.text(.945, position[1], value, ha="right", va="center",
                 fontproperties=font(14, True), color=theme["text"])


def save(fig, filename):
    fig.savefig(ASSETS / filename, dpi=180, facecolor=fig.get_facecolor(),
                metadata={"Software": "Tokenonaut"})
    plt.close(fig)


def coverage():
    path = ROOT / "data" / "atlas-coverage.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        counts = Counter(row["execution_status"] for row in csv.DictReader(stream))
    outcomes = sorted(counts, key=lambda outcome: -counts[outcome])
    names = [ATLAS_OUTCOMES[outcome] for outcome in outcomes]
    values = [counts[outcome] for outcome in outcomes]
    total = sum(values)
    fig = frame(LIGHT, 5.85, "SANDBOX ATLAS  /  29 NOV 2026",
                "How far did testing get?", f"One assigned research outcome per candidate · {total} candidates")
    ax = rows_axis(fig, LIGHT, names, (.49, .141, .36, .572))
    ax.set_xlim(0, max(values))
    ax.set_xticks([])
    ax.barh(range(len(values)), values, height=.45, color=LIGHT["accent"])
    values_column(fig, ax, LIGHT, [str(value) for value in values])
    fig.text(.055, .055, "Source: data/atlas-coverage.csv", color=LIGHT["muted"],
             fontproperties=font(11, True))
    save(fig, "atlas-outcomes.png")


PROFILE_NAMES = {
    "agent-sandbox": "K8s agent-sandbox",
    "agent-sandbox-gvisor": "K8s agent-sandbox / gVisor",
    "boxlite": "BoxLite",
    "docker-local": "Local Docker",
    "gvisor": "Docker / gVisor",
    "kata": "Docker / Kata",
    "microsandbox-cli": "microsandbox CLI",
    "microsandbox": "microsandbox SDK",
    "opensandbox": "OpenSandbox",
    "smolvm": "smolvm",
}


def startup():
    path = ROOT / "community" / "ryzen-9800x3d-wsl2" / "trials.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        samples = defaultdict(list)
        for row in csv.DictReader(stream):
            if row["first_code_run_ms"] and row["success"] == "true":
                samples[row["profile"]].append(float(row["first_code_run_ms"]))
    if set(samples) != set(PROFILE_NAMES) or any(len(times) != 50 for times in samples.values()):
        raise ValueError("Check the Python profiles and sample sizes before publishing.")
    p95 = {name: sorted(times)[math.ceil(.95 * len(times)) - 1] for name, times in samples.items()}
    ordered = sorted(p95, key=p95.get)
    names = [PROFILE_NAMES[name] for name in ordered]
    values = [p95[name] for name in ordered]
    fig = frame(DARK, 7.6, "WORKSTATION BENCHMARK  /  24 OCT 2026",
                "Time to first Python output", "Create start to verified hello · nearest-rank p95 · 50 trials per profile")
    ax = rows_axis(fig, DARK, names, (.48, .206, .32, .514))
    ax.set_xscale("log")
    ax.set_xlim(250, 8500)
    ticks = [300, 1000, 3000, 8000]
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels(["300", "1k", "3k", "8k"], fontproperties=font(11, True),
                       color=DARK["muted"])
    ax.tick_params(axis="x", pad=5)
    ax.grid(axis="x", color=DARK["line"], linewidth=.8)
    ax.set_axisbelow(True)
    for y in range(len(values)):
        ax.axhline(y, color=DARK["line"], linewidth=.6)
    ax.scatter(values, range(len(values)), color=DARK["accent"], edgecolors=DARK["bg"],
               linewidth=1.2, s=80, zorder=3)
    values_column(fig, ax, DARK, [f"{value:,.1f}" for value in values])
    fig.text(.48, .751, "LOG SCALE", color=DARK["muted"], fontproperties=font(10, True))
    fig.text(.945, .751, "P95 (ms)", ha="right", color=DARK["muted"], fontproperties=font(11, True))
    fig.text(.055, .107, "Ryzen 7 9800X3D · WSL2 · fresh instances · local images · OS cache retained",
             color=DARK["muted"], fontproperties=font(11))
    fig.text(.055, .056, "Source: community/ryzen-9800x3d-wsl2/trials.csv",
             color=DARK["muted"], fontproperties=font(11, True))
    save(fig, "workstation-python-p95.png")


if __name__ == "__main__":
    coverage()
    startup()
