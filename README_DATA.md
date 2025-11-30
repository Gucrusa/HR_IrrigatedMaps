# Data directory

This folder is intentionally empty in the public repository.

To reproduce experiments inspired by:

Gutiérrez-Cabrera, R., Tarquis, A.M., & Borondo, J. (2025).
*A Machine Learning Approach to Generate High-Resolution Maps of Irrigated Olive Groves*.
Land, 14(5), 1001. https://doi.org/10.3390/land14051001

you will need to provide your own local copies of:

- Parcel-level geospatial datasets (catastro / SIGPAC) with irrigation labels.
- Pre-processed parcel-level feature tables (NDVI time series per week).
- Pixel-level feature tables derived from Sentinel-2 NDVI (e.g. exported from Google Earth Engine).

Suggested filenames (to match the example notebooks):

- `data/parcels_with_features.gpkg`
- `data/pixels_features.csv`

You may adapt the paths and filenames in the notebooks to your own structure.
