import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data

from utils.model_loader import (
    load_classification_model,
    load_classification_metadata,
    load_classification_encoder
)

from utils.prediction_inputs import prediction_inputs


st.set_page_config(
    page_title="TravelIQ | Visit Mode Prediction",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Visit Mode Prediction")

st.caption(
    "Predict likely tourist travel behaviour "
    "based on destination and visitor characteristics."
)

df = load_data()

model = load_classification_model()

metadata = load_classification_metadata()

encoder = load_classification_encoder()

st.divider()


# ==========================================
# MODEL KPIs
# ==========================================

metrics = metadata["final_metrics"]

c1, c2, c3 = st.columns(3)

c1.metric(
    "Classification Model",
    metadata["best_model"]
)

c2.metric(
    "Test Accuracy",
    f"{metrics['Accuracy']:.2%}"
)

c3.metric(
    "Macro F1 Score",
    f"{metrics['MacroF1']:.2%}"
)

st.divider()


# ==========================================
# INPUT FORM
# ==========================================

st.subheader("Enter Tourist Details")

input_df = prediction_inputs(
    df,
    include_regression=False
)

input_df = input_df[metadata["features"]]


# ==========================================
# MODEL PREDICTION
# ==========================================

if st.button(
    "Predict Visit Mode",
    type="primary",
    width="stretch"
):

    try:

        prediction = model.predict(input_df)

        predicted_mode = encoder.inverse_transform(
            prediction.astype(int)
        )[0]

        probabilities = model.predict_proba(
            input_df
        )[0]

        class_names = encoder.inverse_transform(
            model.classes_.astype(int)
        )

        probability_df = pd.DataFrame({
            "VisitMode": class_names,
            "ModelScore": probabilities
        })

        probability_df = probability_df.sort_values(
            "ModelScore",
            ascending=False
        )

        probability_df["ScorePercent"] = (
            probability_df["ModelScore"] * 100
        )

        st.divider()

        st.subheader("Prediction Results")

        a, b = st.columns(2)

        a.metric(
            "Predicted Visit Mode",
            predicted_mode
        )

        predicted_score = probability_df.loc[
            probability_df["VisitMode"] == predicted_mode,
            "ModelScore"
        ].iloc[0]

        b.metric(
            "Predicted Class Score",
            f"{predicted_score:.2%}"
        )

        fig = px.bar(
            probability_df,
            x="ScorePercent",
            y="VisitMode",
            orientation="h",
            text_auto=".2f",
            title="Visit Mode Model Scores",
            color_discrete_sequence=["#0F766E"]
        )

        fig.update_layout(
            yaxis={
                "categoryorder": "total ascending"
            },
            xaxis_title="Model Score (%)",
            yaxis_title="Visit Mode",
            height=400
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

        st.dataframe(
            probability_df[
                ["VisitMode", "ScorePercent"]
            ],
            hide_index=True,
            width="stretch"
        )

        with st.expander("View Model Input Data"):

            st.dataframe(
                input_df,
                width="stretch"
            )

    except Exception as error:

        st.error(f"Prediction failed: {error}")


st.divider()

st.warning(
    "The classification model has limited accuracy. "
    "Its class-weighted probability scores are not "
    "calibrated and should not be interpreted as "
    "reliable real-world probabilities."
)

st.caption(
    "TravelIQ | Machine Learning | Classification"
)