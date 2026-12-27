#!/usr/bin/env python3
"""Core helpers for building numbered analyses."""
from metrics import fmt

SECTIONS = [
    ("coverage", "Coverage & structure", "التغطية والبنية"),
    ("timing", "Timing & cadence", "التوقيت والإيقاع"),
    ("recency", "Recency & gaps", "الحداثة والفجوات"),
    ("documents", "Documentation & languages", "الوثائق واللغات"),
    ("regions", "Regional comparison", "المقارنة الإقليمية"),
    ("focus", "Country focus", "دول محورية"),
    ("anomalies", "Anomalies & data quality", "الشواذ وجودة البيانات"),
    ("simulations", "Simulations", "المحاكاة"),
]

ANALYSES = []


def bi(en, ar):
    return {"en": en, "ar": ar}


def fig(key, label, value, indicator, year):
    """A figure. label/indicator are (en, ar) tuples; value is a plain string."""
    return {"k": key, "label": bi(*label), "v": str(value), "ind": bi(*indicator), "year": str(year)}


def add(section, title, figures, formula, assumption, conclusion, country=None):
    ANALYSES.append({
        "section": section,
        "country": country,
        "title": bi(*title),
        "figures": figures,
        "formula": bi(*formula),
        "assumption": bi(*assumption),
        "conclusion": bi(*conclusion),
    })


def finalize():
    for i, a in enumerate(ANALYSES, 1):
        a["n"] = i
        a["id"] = f"A{i:03d}"
    return ANALYSES
