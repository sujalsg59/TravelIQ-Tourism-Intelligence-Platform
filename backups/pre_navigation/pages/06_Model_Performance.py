import streamlit as st
import pandas as pd
from pathlib import Path

from utils.model_loader import (
    load_regression_metadata,
    load_classification_metadata,
    load_recommendation_metadata
)


st.set_page_config(
    page_title="TravelIQ | Model Performance",
    page_icon="📊",
    layout="wide"
)

ROOT = Path(__file__).resolve().parents[1]

CHART_DIR = ROOT / "outputs" / "charts"

METRIC_DIR = ROOT / "outputs" / "model_metrics"


st.title("📊 Machine Learning Performance")

st.caption(
    "Model evaluation, comparison, "
    "error analysis and recommendation quality."
)


regression = load_regression_metadata()

classification = load_classification_metadata()

recommendation = load_recommendation_metadata()


def show_chart(folder, filename):

    path = CHART_DIR / folder / filename

    if path.exists():

        st.image(
            str(path),
            width="stretch"
        )

    else:

        st.warning(f"Chart not found: {filename}")


def show_report(filename):

    path = METRIC_DIR / filename

    if path.exists():

        report = pd.read_csv(path)

        st.dataframe(
            report,
            hide_index=True,
            width="stretch"
        )

    else:

        st.warning(f"Report not found: {filename}")


tab1, tab2, tab3 = st.tabs([
    "Rating Regression",
    "Visit Mode Classification",
    "Recommendation System"
])


# ==========================================
# REGRESSION PERFORMANCE
# ==========================================

with tab1:

    st.subheader("Rating Prediction Performance")

    metrics = regression["test_metrics"]

    a, b, c, d = st.columns(4)

    a.metric("MAE", f"{metrics['MAE']:.4f}")

    b.metric("MSE", f"{metrics['MSE']:.4f}")

    c.metric("RMSE", f"{metrics['RMSE']:.4f}")

    d.metric("R²", f"{metrics['R2']:.4f}")

    st.success(
        f"Selected model: {regression['model_name']}"
    )

    st.subheader("Model Comparison")

    show_report(
        "regression_model_comparison.csv"
    )

    a, b = st.columns(2)

    with a:

        show_chart(
            "regression",
            "01_Model_RMSE_Comparison.png"
        )

    with b:

        show_chart(
            "regression",
            "02_Model_R2_Comparison.png"
        )

    st.subheader("Prediction and Error Analysis")

    a, b = st.columns(2)

    with a:

        show_chart(
            "regression",
            "03_Actual_vs_Predicted.png"
        )

    with b:

        show_chart(
            "regression",
            "04_Residual_Distribution.png"
        )

    a, b = st.columns(2)

    with a:

        show_chart(
            "regression",
            "05_Error_by_Rating.png"
        )

    with b:

        show_chart(
            "regression",
            "06_Feature_Importance.png"
        )

    st.info(
        "The model captures a limited proportion "
        "of rating variability. Additional tourist "
        "preference features may improve performance."
    )


# ==========================================
# CLASSIFICATION PERFORMANCE
# ==========================================

with tab2:

    st.subheader("Visit Mode Classification Performance")

    metrics = classification["final_metrics"]

    a, b, c, d = st.columns(4)

    a.metric(
        "Accuracy",
        f"{metrics['Accuracy']:.2%}"
    )

    b.metric(
        "Macro Precision",
        f"{metrics['MacroPrecision']:.2%}"
    )

    c.metric(
        "Macro Recall",
        f"{metrics['MacroRecall']:.2%}"
    )

    d.metric(
        "Macro F1",
        f"{metrics['MacroF1']:.2%}"
    )

    st.success(
        f"Selected model: {classification['best_model']}"
    )

    st.subheader("Classification Model Comparison")

    show_report(
        "classification_model_comparison.csv"
    )

    a, b = st.columns(2)

    with a:

        show_chart(
            "classification",
            "03_model_comparison.png"
        )

    with b:

        show_chart(
            "classification",
            "04_multiple_metrics.png"
        )

    st.subheader("Confusion Matrix Analysis")

    a, b = st.columns(2)

    with a:

        show_chart(
            "classification",
            "05_confusion_matrix.png"
        )

    with b:

        show_chart(
            "classification",
            "06_normalized_confusion_matrix.png"
        )

    st.subheader("Class-wise Performance")

    show_report(
        "classification_detailed_report.csv"
    )

    a, b = st.columns(2)

    with a:

        show_chart(
            "classification",
            "07_classwise_performance.png"
        )

    with b:

        show_chart(
            "classification",
            "08_feature_importance.png"
        )

    st.warning(
        "The model has limited predictive performance. "
        "Class imbalance and missing behavioural "
        "features should be considered."
    )


# ==========================================
# RECOMMENDATION PERFORMANCE
# ==========================================

with tab3:

    st.subheader("Offline Recommendation Evaluation")

    metrics = recommendation["final_test_metrics"]

    a, b, c = st.columns(3)

    a.metric(
        "Precision@5",
        f"{metrics['Precision@5']:.2%}"
    )

    b.metric(
        "Recall@5",
        f"{metrics['Recall@5']:.2%}"
    )

    c.metric(
        "MAP@5",
        f"{metrics['MAP@5']:.4f}"
    )

    a, b, c = st.columns(3)

    a.metric(
        "NDCG@5",
        f"{metrics['NDCG@5']:.4f}"
    )

    b.metric(
        "Catalog Coverage",
        f"{metrics['CatalogCoverage']:.2%}"
    )

    c.metric(
        "Evaluated Tourists",
        f"{int(metrics['EvaluatedUsers']):,}"
    )

    st.success(
        "Selected offline recommendation method: "
        f"{recommendation['best_method'].title()}"
    )

    st.subheader("Recommendation Method Comparison")

    show_report(
        "recommendation_model_comparison.csv"
    )

    a, b = st.columns(2)

    with a:

        show_chart(
            "recommendation",
            "05_model_comparison.png"
        )

    with b:

        show_chart(
            "recommendation",
            "06_final_model_performance.png"
        )

    st.subheader("Attraction Similarity Analysis")

    a, b = st.columns(2)

    with a:

        show_chart(
            "recommendation",
            "03_content_similarity_heatmap.png"
        )

    with b:

        show_chart(
            "recommendation",
            "04_collaborative_similarity_heatmap.png"
        )

    st.info(
        "These results were measured using random "
        "leave-one-out interaction holdout. "
        "They represent offline evaluation and "
        "not live production performance."
    )


st.divider()

st.caption(
    "TravelIQ | Model Evaluation and Explainability"
)