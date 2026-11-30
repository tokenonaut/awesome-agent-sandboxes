"""Assemble the explicitly published files for GitHub Pages."""

import argparse
import shutil
from pathlib import Path

from catalog_data import ROOT

FILES = (
    "pages/index.html",
    "pages/overview.css",
    "pages/catalog.js",
    "pages/catalog.json",
    "assets/startup.png",
    "pages/astronaut.webp",
    "pages/Inter-Variable.ttf",
    "pages/IBMPlexMono-Regular.ttf",
    "pages/Inter-OFL.txt",
    "pages/IBMPlexMono-OFL.txt",
)


def build(destination):
    destination.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copyfile(ROOT / name, destination / Path(name).name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    build(parser.parse_args().destination)
