# Mineralis — Open Proof-of-Concept for Ilesha Gold Prospectivity

An open, reproducible pipeline for data-driven gold prospectivity mapping in the
Ife–Ilesha Schist Belt, southwestern Nigeria — built with open tools, independent
of expensive proprietary software.

## Why

Finding mineral wealth still depends on a long, costly chain of reconnaissance,
and the tools that do it well are locked behind expensive proprietary software.
Across Nigeria and much of the Global South, that market was never really served.
This project is a proof of concept that credible, geologically-grounded
exploration targeting can be built openly, in Python, so local geoscientists,
junior explorers, and surveys can find and steward their own mineral wealth.

## What this is

A working-in-progress study and pipeline that combines geophysical, remote-sensing,
and structural data with machine learning to produce ranked, geologically-validated
gold-prospectivity targets for the Ilesha belt. This repository holds the learnings,
methods, and the open pipeline as the proof of concept takes shape.

## Approach

- **Geologically-informed features** — geologic controls (proximity to shear
  structures, radiometric alteration, favourable host) translated into model
  features, rather than blind pattern-matching.
- **Reproducible pipeline** — ingest → process → feature-engineer → train →
  validate → rank, in open Python (rasterio, geopandas, numpy, scikit-learn).
- **Honest validation** — spatial cross-validation and rank-based metrics, not
  accuracy, given the scarcity and spatial structure of known occurrences.

## Current progress

- SRTM DEM processing and multi-azimuth / multidirectional hillshade
- Topographic lineament extraction (Canny + probabilistic Hough) with rose-diagram
  orientation analysis — see `notebooks/method.md`
- Airborne geophysical data (aeromagnetic + aeroradiometric) acquired for the
  Ilesha sheet; processing and feature engineering in progress

![Ife–Ilesha SRTM hillshade](notebooks/outputs/extent_map.png)

## Data

This is **open tool, bring-your-own-data**. The SRTM DEM used here is open USGS data
and is included. The airborne geophysical grids are licensed data from the Nigerian
Geological Survey Agency and are **not** redistributed in this repository — the
pipeline reads them from a local path.

## Roadmap

- [x] Terrain processing, hillshade, topographic lineaments
- [ ] Aeromagnetic + radiometric processing and structural interpretation
- [ ] Feature engineering (proximity-to-structure, alteration ratios)
- [ ] Model training, spatial cross-validation, and ranked target maps
- [ ] First validated gold-prospectivity report for the Ilesha belt — *coming soon*
- [ ] Extension to a second commodity as portability proof

## Status

Active proof of concept. Research and build in progress.

---

*Philip Okiokio — [github.com/philipokiokio](https://github.com/philipokiokio)*