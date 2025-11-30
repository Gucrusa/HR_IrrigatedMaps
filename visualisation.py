"""Visualisation helpers for geospatial probability maps."""

from __future__ import annotations

from typing import Optional

import geopandas as gpd
import pandas as pd
import folium
import branca.colormap as cmp
from folium import GeoJson


def make_pixel_probability_map(
    df: pd.DataFrame,
    lat_col: str = "latitude",
    lon_col: str = "longitude",
    proba_col: str = "prob_irrigated",
    label_col: Optional[str] = None,
    zoom_start: int = 15,
) -> folium.Map:
    """Create a Folium map with circle markers coloured by probability."""
    center_lat = df[lat_col].median()
    center_lon = df[lon_col].median()

    vmin = df[proba_col].quantile(0.01)
    vmax = df[proba_col].quantile(0.99)

    colormap = cmp.LinearColormap(["yellow", "green", "purple"], vmin=vmin, vmax=vmax)
    colormap.caption = "Probability of irrigated pixel"

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=zoom_start,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        name="Esri Satellite",
    )

    for _, row in df.iterrows():
        color = colormap(row[proba_col])
        popup_txt = f"Prob: {row[proba_col]:.3f}"
        if label_col is not None and label_col in df.columns:
            popup_txt += f" | label={row[label_col]}"

        folium.CircleMarker(
            location=[row[lat_col], row[lon_col]],
            radius=4,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.9,
            popup=popup_txt,
        ).add_to(m)

    colormap.add_to(m)
    return m


def make_parcel_probability_map(
    gdf: gpd.GeoDataFrame,
    proba_col: str = "prob_irrigated",
    label_col: Optional[str] = None,
    zoom_start: int = 13,
) -> folium.Map:
    """Create a parcel-level probability map using the GeoDataFrame geometry."""
    if gdf.crs is None or gdf.crs.to_epsg() != 4326:
        gdf = gdf.to_crs(epsg=4326)

    vmin = gdf[proba_col].quantile(0.01)
    vmax = gdf[proba_col].quantile(0.99)
    colormap = cmp.LinearColormap(["yellow", "green", "purple"], vmin=vmin, vmax=vmax)
    colormap.caption = "Probability of irrigated parcel"

    centroid = gdf.geometry.centroid
    center_lat = float(centroid.y.mean())
    center_lon = float(centroid.x.mean())

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=zoom_start,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        name="Esri Satellite",
    )

    def style_function(feature):
        prob = feature["properties"][proba_col]
        color = colormap(prob)
        return {
            "fillColor": color,
            "color": None,
            "weight": 0.5,
            "fillOpacity": 0.7,
        }

    tooltip_fields = [proba_col]
    tooltip_aliases = ["Prob irrigated"]
    if label_col is not None and label_col in gdf.columns:
        tooltip_fields.append(label_col)
        tooltip_aliases.append("Label")

    gj = GeoJson(
        data=gdf.__geo_interface__,
        style_function=style_function,
        tooltip=folium.GeoJsonTooltip(fields=tooltip_fields, aliases=tooltip_aliases),
    )

    gj.add_to(m)
    colormap.add_to(m)
    return m
