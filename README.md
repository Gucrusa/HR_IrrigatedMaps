# High-Resolution Irrigation Maps for Olive Groves (XGBoost + Remote Sensing)

This repository contains a reproducible code inspired by the workflow described in:

> Gutiérrez-Cabrera, R., Tarquis, A.M., & Borondo, J. (2025).  
> *A Machine Learning Approach to Generate High-Resolution Maps of Irrigated Olive Groves*.  
> Land, 14(5), 1001. https://doi.org/10.3390/land14051001

The goal is to demonstrate how remote sensing, geospatial analysis and machine learning can be combined
to generate **parcel-level and pixel-level probability maps** in irrigated olive systems.

## Repository structure

```text
land-irrigated-olive-maps/
├── notebooks/
│   ├── 01_parcel_probability_map.ipynb     # parcel-level XGBoost + probability map
│   ├── 02_pixel_probability_map.ipynb      # pixel-level XGBoost + probability map
│   └── 03_pixel_viewer_labeller.ipynb      # interactive pixel viewer & labelling tool
├── src/
│   ├── features_preprocessing.py           # helper functions to select features, ensure CRS
│   ├── modelling.py                        # XGBoost training and evaluation utilities
│   └── visualisation.py                    # helpers for Folium-based probability maps
├── data/
│   └── README_DATA.md                      # instructions for providing local datasets
├── figs/                                   # optional: export figures here
├── requirements.txt                        # Python dependencies
├── LICENSE                                 # MIT license
└── README.md                               # this file
```

## Main components

### 1. Parcel-level probability maps

`notebooks/01_parcel_probability_map.ipynb`:

- Load a parcel-level GeoDataFrame with irrigation labels and features.
- Select numeric features and prepare the target.
- Load (or train) a binary **XGBoost** classifier.
- Compute the probability of each parcel being irrigated.
- Evaluate model performance (accuracy, precision, recall, F1, ROC-AUC).
- Visualise the results as an interactive **parcel-level probability map** using Folium.

### 2. Pixel-level probability maps

`notebooks/02_pixel_probability_map.ipynb`:

- Load a pixel-level feature table (e.g. NDVI time series + metadata).
- Apply a pre-trained XGBoost model to obtain probabilities for each pixel.
- Attach probabilities back to the pixel table.
- Create an interactive **pixel-level probability map** (circle markers coloured by probability).

## Installation

```bash
pip install -r requirements.txt
```

Then open the notebooks in Jupyter Lab / Jupyter Notebook and adapt the data paths to your local setup.

## Data

The repository does **not** include the original datasets used in the Land article, which are subject
to their own licensing and access conditions.

Please read `data/README_DATA.md` for hints on how to organise your own parcel-level and
pixel-level feature tables to run the notebooks.

## Citation

If this code structure or the ideas behind it are useful in your work, please consider citing:

> Gutiérrez-Cabrera, R., Tarquis, A.M., & Borondo, J. (2025).  
> *A Machine Learning Approach to Generate High-Resolution Maps of Irrigated Olive Groves*.  
> Land, 14(5), 1001. https://doi.org/10.3390/land14051001
