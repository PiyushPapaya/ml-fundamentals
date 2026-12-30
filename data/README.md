# Data sources

Most files are downloaded on first use into `data/cache/`, which is not part of the repository. `mlf/data.py` checks every download against a SHA-256 hash and stops if the content has changed.

| Notebook | Source | Rows | Notes |
|---|---|---:|---|
| 01 Student scores | [Student Academic Performance Trends](https://www.kaggle.com/datasets/emanfatima2025/student-academic-performance-trends), via a [public copy](https://github.com/notice4/public-datasets-for-analytics) | 200 | The Kaggle page no longer allows downloads. The copy reproduces the results of my 2025 notebook to the last digit. |
| 02 Diabetes | [Pima Indians Diabetes](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database), via [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets) | 768 | Originally from the US National Institute of Diabetes and Digestive and Kidney Diseases |
| 03 House prices | [Housing Prices](https://www.kaggle.com/datasets/yasserh/housing-prices-dataset) | 545 | CC0. City and currency are not stated. |
| 04 Breast cancer | [Breast Cancer Wisconsin (Diagnostic)](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data) | 569 | CC BY-NC-SA 4.0 |
| 05 Insurance costs | [Medical Cost Personal Datasets](https://www.kaggle.com/datasets/mirichoi0218/insurance) | 1,338 | Open Database License. From *Machine Learning with R* by Brett Lantz; simulated. |
| 06 Mall customers | [Mall Customers](https://www.kaggle.com/datasets/shwetabh123/mall-customers) | 200 | CC0 |
| 07 California housing | [California Housing Prices](https://www.kaggle.com/datasets/camnugent/california-housing-prices) | 20,640 | CC0. 1990 census. |
| 08 CO₂ | [NOAA Global Monitoring Laboratory](https://gml.noaa.gov/ccgg/trends/) | 825 | `co2_mm_mlo.csv`, snapshot of 16 December 2026 |
| 09 US GDP | statsmodels `macrodata` and [FRED GDPC1](https://fred.stlouisfed.org/series/GDPC1) | 203 and 319 | `GDPC1.csv`, snapshot of 30 December 2026 |

The two snapshots are stored here because the originals grow and get revised, which would change the results.

Citation for the CO₂ data: Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/).
