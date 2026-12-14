import streamlit as st
import plotly.express as px

from utils.data_loader import load_data

from utils.model_loader import (
    load_recommendation_model,
    load_recommendation_metadata
)

from utils.recommendation_engine import (
    generate_recommendations
)


st.set_page_config(
    page_title="TravelIQ | Recommendations",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 Personalized Attraction Recommendations")

st.caption(
    "Discover relevant attractions based on "
    "tourist history and destination preferences."
)

df = load_data()

artifact = load_recommendation_model()

metadata = load_recommendation_metadata()

st.divider()


# ==========================================
# SYSTEM KPIs
# ==========================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Tourist Profiles",
    f"{metadata['total_users']:,}"
)

c2.metric(
    "Available Attractions",
    metadata["total_attractions"]
)

c3.metric(
    "Offline Best Method",
    metadata["best_method"].title()
)

st.divider()


# ==========================================
# USER INPUTS
# ==========================================

st.subheader("Recommendation Preferences")

tourist_status = st.radio(
    "Tourist Profile",
    ["Existing Tourist", "New Tourist"],
    horizontal=True
)

method_labels = {
    "Collaborative Filtering": "collaborative",
    "Content-Based Filtering": "content",
    "Hybrid Recommendation": "hybrid",
    "Popularity-Based": "popularity"
}

method_label = st.selectbox(
    "Recommendation Method",
    list(method_labels.keys())
)

method = method_labels[method_label]

top_n = st.slider(
    "Number of Recommendations",
    min_value=3,
    max_value=10,
    value=5
)

user_id = None

preferred_id = None

attractions = (
    df[
        ["AttractionId", "Attraction"]
    ]
    .drop_duplicates("AttractionId")
    .sort_values("Attraction")
)

attraction_lookup = dict(
    zip(
        attractions["AttractionId"],
        attractions["Attraction"]
    )
)

if tourist_status == "Existing Tourist":

    user_ids = sorted(
        artifact["user_to_index"].keys()
    )

    user_id = st.selectbox(
        "Select Tourist ID",
        user_ids
    )

    history = df[
        df["UserId"] == user_id
    ]

    st.caption(
        f"Recorded visits: {len(history)}"
    )

    with st.expander("View Tourist Visit History"):

        st.dataframe(
            history[
                [
                    "Attraction",
                    "Rating",
                    "VisitYear",
                    "VisitMode"
                ]
            ],
            hide_index=True,
            width="stretch"
        )

else:

    preferred_id = st.selectbox(
        "Select an Attraction You Like",
        options=[None] + list(attraction_lookup.keys()),
        format_func=lambda x: (
            "No preference"
            if x is None
            else attraction_lookup[x]
        )
    )


# ==========================================
# GENERATE RECOMMENDATIONS
# ==========================================

if st.button(
    "Generate Recommendations",
    type="primary",
    width="stretch"
):

    try:

        recommendations, actual_method = (
            generate_recommendations(
                artifact=artifact,
                user_id=user_id,
                preferred_attraction_id=preferred_id,
                method=method,
                top_n=top_n
            )
        )

        summary = (
            df.groupby("AttractionId")
            .agg(
                Attraction=("Attraction", "first"),
                AttractionType=("AttractionType", "first"),
                City=("AttractionCity", "first"),
                Province=("AttractionProvince", "first"),
                AverageRating=("Rating", "mean"),
                TotalVisits=("Rating", "size")
            )
            .reset_index()
        )

        results = recommendations.merge(
            summary,
            on="AttractionId",
            how="left",
            validate="one_to_one"
        )

        st.divider()

        st.subheader("Recommended Attractions")

        st.caption(
            f"Method used: {actual_method.title()}"
        )

        if results.empty:

            st.warning(
                "No eligible unvisited attractions found."
            )

        else:

            for _, row in results.iterrows():

                with st.container(border=True):

                    st.subheader(
                        f"{int(row['Rank'])}. "
                        f"{row['Attraction']}"
                    )

                    st.caption(
                        f"{row['AttractionType']} | "
                        f"{row['City']} | "
                        f"{row['Province']}"
                    )

                    a, b, c = st.columns(3)

                    a.metric(
                        "Average Rating",
                        f"{row['AverageRating']:.2f}/5"
                    )

                    b.metric(
                        "Historical Visits",
                        f"{row['TotalVisits']:,}"
                    )

                    c.metric(
                        "Ranking Score",
                        f"{row['RecommendationScore']:.4f}"
                    )

            fig = px.bar(
                results,
                x="RecommendationScore",
                y="Attraction",
                orientation="h",
                title="Recommendation Ranking",
                color_discrete_sequence=["#0F766E"]
            )

            fig.update_layout(
                yaxis={
                    "categoryorder": "total ascending"
                }
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

            st.download_button(
                "Download Recommendations",
                data=results.to_csv(index=False),
                file_name="tourism_recommendations.csv",
                mime="text/csv"
            )

    except Exception as error:

        st.error(
            f"Recommendation generation failed: {error}"
        )


st.divider()

st.caption(
    "Ranking scores are relative recommendation scores, "
    "not probabilities or predicted tourist ratings."
)

st.caption(
    "TravelIQ | Personalized Recommendation System"
)