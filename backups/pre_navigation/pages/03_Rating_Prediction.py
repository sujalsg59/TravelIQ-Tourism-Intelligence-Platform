import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from utils.data_loader import load_data

from utils.model_loader import (
    load_regression_model,
    load_regression_metadata
)

from utils.prediction_inputs import prediction_inputs


st.set_page_config(
    page_title="TravelIQ | Rating Prediction",
    page_icon="⭐",
    layout="wide"
)

st.title("⭐ Attraction Rating Prediction")

st.caption(
    "Predict expected tourist satisfaction "
    "using machine learning."
)

df = load_data()

model = load_regression_model()

metadata = load_regression_metadata()

st.divider()


# ==========================================
# MODEL INFORMATION
# ==========================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Prediction Model",
    metadata["model_name"]
)

c2.metric(
    "Training Records",
    f"{metadata['training_records']:,}"
)

c3.metric(
    "Test RMSE",
    f"{metadata['test_metrics']['RMSE']:.4f}"
)

st.divider()


# ==========================================
# PREDICTION INPUTS
# ==========================================

st.subheader("Enter Tourist and Visit Details")

input_df = prediction_inputs(
    df,
    include_regression=True
)

features = metadata["features"]

input_df = input_df[features]


# ==========================================
# PREDICTION
# ==========================================

if st.button(
    "Predict Tourist Rating",
    type="primary",
    width="stretch"
):

    try:

        raw_prediction = float(
            model.predict(input_df)[0]
        )

        prediction = float(
            np.clip(raw_prediction, 1, 5)
        )

        attraction = input_df["Attraction"].iloc[0]

        historical = df[
            df["Attraction"] == attraction
        ]

        historical_rating = historical["Rating"].mean()

        st.divider()

        st.subheader("Prediction Results")

        a, b, c = st.columns(3)

        a.metric(
            "Predicted Rating",
            f"{prediction:.2f} / 5"
        )

        b.metric(
            "Historical Average Rating",
            f"{historical_rating:.2f} / 5"
        )

        c.metric(
            "Historical Visits",
            f"{len(historical):,}"
        )

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=prediction,
                number={"suffix": " / 5"},
                title={
                    "text": "Expected Tourist Satisfaction"
                },
                gauge={
                    "axis": {"range": [1, 5]},
                    "bar": {"color": "#0F766E"},
                    "steps": [
                        {
                            "range": [1, 2],
                            "color": "#FECACA"
                        },
                        {
                            "range": [2, 3],
                            "color": "#FDE68A"
                        },
                        {
                            "range": [3, 4],
                            "color": "#BFDBFE"
                        },
                        {
                            "range": [4, 5],
                            "color": "#BBF7D0"
                        }
                    ]
                }
            )
        )

        fig.update_layout(height=350)

        st.plotly_chart(
            fig,
            width="stretch"
        )

        if prediction >= 4:

            st.success(
                "High expected tourist satisfaction."
            )

        elif prediction >= 3:

            st.info(
                "Moderate expected tourist satisfaction."
            )

        else:

            st.warning(
                "Potentially low tourist satisfaction."
            )

        st.caption(
            "This is a statistical estimate, "
            "not a guaranteed tourist rating."
        )

        with st.expander("View Model Input Data"):

            st.dataframe(
                input_df,
                width="stretch"
            )

    except Exception as error:

        st.error(f"Prediction failed: {error}")


st.divider()

st.info(
    "Model limitation: The test RMSE is approximately "
    "0.90 rating points and R² is approximately 0.11. "
    "Predictions should be used as indicative estimates."
)

st.caption(
    "TravelIQ | Machine Learning | Rating Regression"
)