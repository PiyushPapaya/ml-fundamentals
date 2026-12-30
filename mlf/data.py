"""Download the datasets once, check them against a SHA-256 hash, and load them."""

import hashlib
import io
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
KAGGLE = "https://www.kaggle.com/api/v1/datasets/download/"
PIMA_COLUMNS = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin",
    "BMI", "DiabetesPedigreeFunction", "Age", "Outcome",
]

# name: (url, file inside the zip or None, sha256 of the csv)
SOURCES = {
    "students": (
        "https://raw.githubusercontent.com/notice4/public-datasets-for-analytics/"
        "152674ab061537551ee7fcaad1afb8740738843b/datasets/student_exam_scores.csv",
        None,
        "6d318aa7e7bce185acf72bd83b9195aba55252a8c21a5f7bad355ad1ae58b784",
    ),
    "pima": (
        "https://raw.githubusercontent.com/jbrownlee/Datasets/master/"
        "pima-indians-diabetes.data.csv",
        None,
        "6bfe5d0f379d17a0e0819b996407e3c09bf80febd4287f2ed212190dfff154af",
    ),
    "housing": (
        KAGGLE + "yasserh/housing-prices-dataset",
        "Housing.csv",
        "a8ef508351b4d6e87b23a831cf316a3d53c794ed9d969c7b697a865a60a3d65f",
    ),
    "breast_cancer": (
        KAGGLE + "uciml/breast-cancer-wisconsin-data",
        "data.csv",
        "1425d9affa78ba8e53afc81d0ef8a19069ee10c4b21fe89b3cf514071b12ee33",
    ),
    "insurance": (
        KAGGLE + "mirichoi0218/insurance",
        "insurance.csv",
        "388eff679557d08ac19f463d025de5e0b4adc482537c8456d19934d78621fd47",
    ),
    "mall": (
        KAGGLE + "shwetabh123/mall-customers",
        "Mall_Customers.csv",
        "293887b3a8de822afa42629d01c2679006adcc8269890b19eba1ff8ab4a49075",
    ),
    "california": (
        KAGGLE + "camnugent/california-housing-prices",
        "housing.csv",
        "8a3727f4cf54ac1a327f69b1d5b4db54c5834ea81c6e4efc0d163300022a685e",
    ),
}


def fetch(name):
    """Return the path of the cached csv, downloading it on first use."""
    url, member, sha256 = SOURCES[name]
    path = DATA / "cache" / f"{name}.csv"
    if not path.exists():
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            content = response.read()
        if member:
            content = zipfile.ZipFile(io.BytesIO(content)).read(member)
        found = hashlib.sha256(content).hexdigest()
        if found != sha256:
            raise ValueError(f"{name}: expected sha256 {sha256}, got {found} from {url}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return path


def load(name):
    if name == "pima":
        return pd.read_csv(fetch(name), header=None, names=PIMA_COLUMNS)
    return pd.read_csv(fetch(name))


def load_noaa_co2():
    """Monthly mean CO2 at Mauna Loa, NOAA GML, snapshot of 16 December 2026."""
    frame = pd.read_csv(DATA / "co2_mm_mlo.csv", comment="#")
    index = pd.PeriodIndex.from_fields(year=frame.year, month=frame.month, freq="M")
    return pd.Series(frame.average.to_numpy(), index=index, name="co2")


def load_fred_gdp():
    """US real GDP (FRED series GDPC1), snapshot of 30 December 2026."""
    frame = pd.read_csv(DATA / "GDPC1.csv", parse_dates=["observation_date"])
    index = frame.observation_date.dt.to_period("Q")
    return pd.Series(frame.GDPC1.to_numpy(), index=index, name="gdp")
