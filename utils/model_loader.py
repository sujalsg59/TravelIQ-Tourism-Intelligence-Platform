import json
import joblib
import streamlit as st
from pathlib import Path


# ==========================================
# PROJECT PATHS
# ==========================================

ROOT = Path(__file__).resolve().parents[1]

MODEL_DIR = ROOT / "models"


# ==========================================
# COMMON MODEL LOADING FUNCTION
# ==========================================

@st.cache_resource
def load_model_file(filename):

    file_path = MODEL_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Model file not found: {file_path}"
        )

    return joblib.load(file_path)


# ==========================================
# COMMON METADATA LOADING FUNCTION
# ==========================================

@st.cache_data
def load_metadata(filename):

    file_path = MODEL_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {file_path}"
        )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ==========================================
# REGRESSION MODEL
# ==========================================

def load_regression_model():

    return load_model_file(
        "regression_model.pkl"
    )


def load_regression_metadata():

    return load_metadata(
        "regression_metadata.json"
    )


# ==========================================
# CLASSIFICATION MODEL
# ==========================================

def load_classification_model():

    return load_model_file(
        "classification_model.pkl"
    )


def load_classification_metadata():

    return load_metadata(
        "classification_metadata.json"
    )


def load_classification_encoder():

    return load_model_file(
        "classification_label_encoder.pkl"
    )


# ==========================================
# RECOMMENDATION MODEL
# ==========================================

def load_recommendation_model():

    return load_model_file(
        "recommendation_model.pkl"
    )


def load_recommendation_metadata():

    return load_metadata(
        "recommendation_metadata.json"
    )