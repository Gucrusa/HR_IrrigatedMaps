"""Feature preprocessing utilities for the irrigated olive groves project.

These functions are intended to support the workflows described in:

    Gutiérrez-Cabrera, R., Tarquis, A.M., & Borondo, J. (2025).
    *A Machine Learning Approach to Generate High-Resolution Maps of Irrigated Olive Groves*.
    Land, 14(5), 1001. https://doi.org/10.3390/land14051001

The focus is on preparing parcel-level and pixel-level feature tables from raw data.
This module only contains generic, non-proprietary logic; paths and I/O should be
adapted by each user to their local datasets.
"""

from __future__ import annotations

from typing import List, Tuple
import pandas as pd
import geopandas as gpd
import numpy as np


def select_feature_columns(
    df: pd.DataFrame,
    label_col: str,
    id_cols: List[str] | None = None,
    exclude_cols: List[str] | None = None,
) -> Tuple[pd.DataFrame, pd.Series, list]:
    """Select numeric feature columns from a (geo)dataframe."""
    if id_cols is None:
        id_cols = []
    if exclude_cols is None:
        exclude_cols = []

    cols_to_exclude = set(id_cols + [label_col] + exclude_cols)
    feature_cols = [
        c
        for c in df.columns
        if c not in cols_to_exclude and np.issubdtype(df[c].dtype, np.number)
    ]

    X = df[feature_cols].copy()
    y = df[label_col].copy()
    return X, y, feature_cols


def ensure_wgs84(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """Ensure that a GeoDataFrame is in WGS84 (EPSG:4326)."""
    if gdf.crs is None or gdf.crs.to_epsg() != 4326:
        gdf = gdf.to_crs(epsg=4326)
    return gdf
