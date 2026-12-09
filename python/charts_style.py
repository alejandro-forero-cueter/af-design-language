"""
AF Design Language — Python Matplotlib / Data Viz Adapter.
Reads tokens.json so charts for presentations, PDFs, and notebooks inherit the exact
Editorial Data Viz (Social Capital restraint) or Concept Deck palette.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

TOKENS_PATH = Path(__file__).resolve().parent.parent / "tokens.json"


def load_tokens() -> dict:
    return json.loads(TOKENS_PATH.read_text(encoding="utf-8"))


def get_palette(
    pack: Literal["editorial_dataviz", "concept_decks"] = "editorial_dataviz",
    accent: str | None = None,
) -> dict:
    tokens = load_tokens()
    accent_key = accent or tokens["accents"]["default"]
    accent_cfg = tokens["accents"]["options"][accent_key]
    pack_cfg = tokens["packs"][pack]
    return {
        "canvas": pack_cfg["canvas"],
        "card": pack_cfg["card"],
        "ink": pack_cfg["ink"],
        "muted": pack_cfg["muted"],
        "bar_neutral": pack_cfg.get("barNeutral", "#C7C9CE"),
        "gridline": pack_cfg.get("gridline", "#E3E2DC"),
        "accent": accent_cfg["hex"],
        "accent_ramp": accent_cfg["ramp"],
        "spectrum": [tokens["palette"]["spectrum"][k]["light"] for k in tokens["palette"]["categoricalOrder"]],
        "positive": tokens["palette"]["spectrum"]["green"]["light"],
        "negative": tokens["palette"]["spectrum"]["red"]["light"],
        "warning": tokens["palette"]["spectrum"]["amber"]["light"],
        "context": tokens["palette"]["semantic"]["context"],
    }


def apply_matplotlib_theme(
    pack: Literal["editorial_dataviz", "concept_decks"] = "editorial_dataviz",
    accent: str | None = None,
) -> dict:
    """Applies AF Design Language rcParams to matplotlib and returns the active palette."""
    import matplotlib as mpl

    pal = get_palette(pack=pack, accent=accent)
    mpl.rcParams.update(
        {
            "figure.facecolor": pal["canvas"],
            "axes.facecolor": pal["canvas"],
            "axes.edgecolor": pal["gridline"],
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "axes.grid": True,
            "axes.grid.axis": "y",
            "grid.color": pal["gridline"],
            "grid.linewidth": 0.8,
            "xtick.color": pal["muted"],
            "ytick.color": pal["muted"],
            "xtick.major.size": 0,
            "ytick.major.size": 0,
            "text.color": pal["ink"],
            "font.family": "sans-serif",
            "font.sans-serif": ["Geist", "Plus Jakarta Sans", "Inter", "Segoe UI", "DejaVu Sans"],
            "axes.prop_cycle": mpl.cycler(color=pal["spectrum"]),
            "savefig.facecolor": pal["canvas"],
            "savefig.dpi": 220,
            "savefig.bbox": "tight",
        }
    )
    return pal
