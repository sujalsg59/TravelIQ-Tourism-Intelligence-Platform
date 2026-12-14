import pandas as pd
import streamlit as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "outputs" / "reports"


@st.cache_data
def load_data():

    file_path = DATA_DIR / "tourism_master_corrected.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    if "VisitDate" in df.columns:
        df["VisitDate"] = pd.to_datetime(
            df["VisitDate"],
            errors="coerce"
        )

    return df


@st.cache_data
def load_attractions():

    df = load_data()

    columns = [
        "AttractionId",
        "Attraction",
        "AttractionType",
        "AttractionCity",
        "AttractionProvince",
        "AttractionCountry",
        "AttractionAddress"
    ]

    return (
        df[columns]
        .drop_duplicates(subset="AttractionId")
        .sort_values("Attraction")
        .reset_index(drop=True)
    )