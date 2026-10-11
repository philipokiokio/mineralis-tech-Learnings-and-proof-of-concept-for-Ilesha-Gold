from dataclasses import dataclass
from typing import Optional

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from shapely.geometry import Point, box

from mineralis.hillshade import hillshade, multidirectional_hillshade


@dataclass
class Location:
    locality: str
    latitude: float
    longitude: float


# ---------- small shared helper (kills the repeated imshow block) ----------
def _show_raster(ax, arr, bounds, cmap="gray", stretch=True):
    vmin = np.nanpercentile(arr, 2) if stretch else None
    vmax = np.nanpercentile(arr, 98) if stretch else None
    ax.imshow(
        arr,
        cmap=cmap,
        vmin=vmin,
        vmax=vmax,
        extent=[bounds.left, bounds.right, bounds.bottom, bounds.top],
    )
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")


# ---------- compute (belongs with pipeline data, not plotting) ----------
def localities_gdf(locations: list[Location]) -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(
        {"name": [loc.locality for loc in locations]},
        geometry=[Point(loc.longitude, loc.latitude) for loc in locations],
        crs="EPSG:4326",
    )


def study_extent(
    localities: gpd.GeoDataFrame, margin: float = 0.08
) -> gpd.GeoDataFrame:
    """Bounding box of the localities plus a margin (degrees). ~0.08 ≈ 9 km."""
    minx, miny, maxx, maxy = localities.total_bounds
    return gpd.GeoDataFrame(
        {"name": ["Study extent"]},
        geometry=[box(minx - margin, miny - margin, maxx + margin, maxy + margin)],
        crs="EPSG:4326",
    )


def _save(fig_name: str):
    safe = fig_name.lower().replace(" ", "_").replace("\u2013", "-")
    plt.savefig(f"outputs/{safe}.png", dpi=200, bbox_inches="tight")


# ---------- viz ----------
def study_area_map(
    hs, bounds, area_name, save_plot=False, locations: Optional[list[Location]] = None
):
    fig, ax = plt.subplots(figsize=(9, 9))
    _show_raster(ax, hs, bounds)

    if locations:
        localities = localities_gdf(locations)
        extent = study_extent(localities)
        extent.boundary.plot(ax=ax, edgecolor="yellow", linewidth=2, zorder=2)
        localities.plot(ax=ax, color="red", markersize=45, zorder=3, edgecolor="white")
        for _, r in localities.iterrows():
            ax.annotate(
                r["name"],
                (r.geometry.x, r.geometry.y),
                color="red",
                fontsize=10,
                fontweight="bold",
                xytext=(5, 5),
                textcoords="offset points",
                zorder=4,
            )

    ax.set_title(f"{area_name} \u2014 study area")
    if save_plot:
        _save(area_name)
    plt.show()


def azimuth_panel(dem, bounds, azimuths=(45, 90, 315, 360), altitude=45, save=False):
    """Compare per-azimuth hillshades side by side."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 14))
    for ax, az in zip(axes.ravel(), azimuths):
        hs_az = hillshade(dem, azimuth=az, altitude=altitude)
        _show_raster(ax, hs_az, bounds)
        ax.set_title(f"Illumination azimuth {az}\u00b0")
    plt.tight_layout()
    if save:
        _save("azimuth_panel")
    plt.show()


def multidirectional_map(
    dem, bounds, azimuths=(45, 90, 315, 360), altitude=45, save=False
):
    """Plot the blended multidirectional hillshade (uses the compute fn)."""
    hs_multi = multidirectional_hillshade(
        dem, azimuths=list(azimuths), altitude=altitude
    )
    fig, ax = plt.subplots(figsize=(10, 10))
    _show_raster(ax, hs_multi, bounds)
    ax.set_title("Multidirectional hillshade (blended azimuths)")
    if save:
        _save("multi_directional_hillshade_blended_azi")
    plt.show()
