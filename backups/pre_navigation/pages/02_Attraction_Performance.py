import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from utils.data_loader import load_data
from utils.filters import apply_filters
from utils.styling import apply_style


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TravelIQ | Attraction Performance",
    page_icon="🏝️",
    layout="wide"
)

apply_style()

PRIMARY = "#0F766E"

df = load_data()

filtered = apply_filters(df)

st.title("🏝️ Attraction Performance")

st.caption(
    "Evaluating Attraction Popularity, "
    "Tourist Satisfaction and Business Opportunities"
)

st.divider()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# ==========================================
# CHART HELPER
# ==========================================

def show_chart(fig):

    fig.update_layout(
        template="plotly_white",
        height=430,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#163047")
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# ATTRACTION PERFORMANCE TABLE
# ==========================================

attraction_summary = (
    filtered.groupby(
        [
            "AttractionId",
            "Attraction",
            "AttractionType"
        ]
    )
    .agg(
        TotalVisits=("UserId", "size"),
        UniqueTourists=("UserId", "nunique"),
        AverageRating=("Rating", "mean"),
        PositiveRatingPct=(
            "Rating",
            lambda x: (x >= 4).mean() * 100
        ),
        NegativeRatingPct=(
            "Rating",
            lambda x: (x <= 2).mean() * 100
        )
    )
    .reset_index()
)


# ==========================================
# KPI CARDS
# ==========================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Attractions",
    filtered["AttractionId"].nunique()
)

c2.metric(
    "Total Visits",
    f"{len(filtered):,}"
)

c3.metric(
    "Average Rating",
    f"{filtered['Rating'].mean():.2f} / 5"
)

c4.metric(
    "Positive Ratings",
    f"{(filtered['Rating'] >= 4).mean() * 100:.2f}%"
)

st.divider()


# ==========================================
# MINIMUM VISIT THRESHOLD
# ==========================================

minimum_visits = st.sidebar.number_input(
    "Minimum Visits for Rating Rankings",
    min_value=1,
    max_value=max(
        1,
        int(attraction_summary["TotalVisits"].max())
    ),
    value=min(
        20,
        int(attraction_summary["TotalVisits"].max())
    ),
    step=1
)

eligible = attraction_summary[
    attraction_summary["TotalVisits"] >= minimum_visits
].copy()


# ==========================================
# CHART 1: MOST VISITED ATTRACTIONS
# ==========================================

top_visited = (
    attraction_summary.nlargest(
        10,
        "TotalVisits"
    )
    .sort_values("TotalVisits")
)

left, right = st.columns(2)

with left:

    fig = px.bar(
        top_visited,
        x="TotalVisits",
        y="Attraction",
        orientation="h",
        text="TotalVisits",
        title="Top 10 Most Visited Attractions",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# CHART 2: HIGHEST RATED ATTRACTIONS
# ==========================================

with right:

    if eligible.empty:

        st.warning(
            "No attractions meet the minimum "
            "visit threshold."
        )

    else:

        top_rated = (
            eligible.nlargest(
                10,
                "AverageRating"
            )
            .sort_values("AverageRating")
        )

        fig = px.bar(
            top_rated,
            x="AverageRating",
            y="Attraction",
            orientation="h",
            text_auto=".2f",
            hover_data=["TotalVisits"],
            title="Top 10 Highest Rated Attractions",
            color_discrete_sequence=["#38BDF8"]
        )

        fig.update_xaxes(range=[0, 5])

        show_chart(fig)


# ==========================================
# CHART 3: LOWEST RATED ATTRACTIONS
# ==========================================

left, right = st.columns(2)

with left:

    if not eligible.empty:

        low_rated = (
            eligible.nsmallest(
                10,
                "AverageRating"
            )
            .sort_values(
                "AverageRating",
                ascending=False
            )
        )

        fig = px.bar(
            low_rated,
            x="AverageRating",
            y="Attraction",
            orientation="h",
            text_auto=".2f",
            hover_data=["TotalVisits"],
            title="Lowest Rated Attractions",
            color_discrete_sequence=["#F59E0B"]
        )

        fig.update_xaxes(range=[0, 5])

        show_chart(fig)


# ==========================================
# CHART 4: ATTRACTION CATEGORY ANALYSIS
# ==========================================

category_summary = (
    filtered.groupby("AttractionType")
    .agg(
        TotalVisits=("UserId", "size"),
        AverageRating=("Rating", "mean")
    )
    .reset_index()
    .sort_values("TotalVisits")
)

with right:

    fig = px.bar(
        category_summary,
        x="TotalVisits",
        y="AttractionType",
        orientation="h",
        text="TotalVisits",
        title="Visits by Attraction Category",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# PERFORMANCE SEGMENTATION
# ==========================================

visit_threshold = (
    attraction_summary["TotalVisits"].median()
)

rating_threshold = 4.0

high_visits = (
    attraction_summary["TotalVisits"]
    >= visit_threshold
)

high_rating = (
    attraction_summary["AverageRating"]
    >= rating_threshold
)

attraction_summary["PerformanceSegment"] = (
    np.select(
        [
            high_visits & high_rating,
            high_visits & ~high_rating,
            ~high_visits & high_rating
        ],
        [
            "Star Attractions",
            "Improvement Priority",
            "Growth Opportunities"
        ],
        default="Low Demand / Low Rating"
    )
)


# ==========================================
# CHART 5: POPULARITY VS SATISFACTION
# ==========================================

fig = px.scatter(
    attraction_summary,
    x="TotalVisits",
    y="AverageRating",
    size="UniqueTourists",
    color="PerformanceSegment",
    hover_name="Attraction",
    hover_data=[
        "AttractionType",
        "PositiveRatingPct"
    ],
    title="Attraction Popularity vs Satisfaction",
    size_max=55,
    color_discrete_map={
        "Star Attractions": "#0F766E",
        "Improvement Priority": "#EF4444",
        "Growth Opportunities": "#38BDF8",
        "Low Demand / Low Rating": "#94A3B8"
    }
)

fig.add_vline(
    x=visit_threshold,
    line_dash="dash"
)

fig.add_hline(
    y=rating_threshold,
    line_dash="dash"
)

fig.update_yaxes(range=[0, 5.2])

show_chart(fig)

st.caption(
    "High popularity is defined using the median "
    "attraction visit count. High satisfaction "
    "means an average rating of at least 4.0."
)


# ==========================================
# CHART 6: POSITIVE RATING PERCENTAGE
# ==========================================

if not eligible.empty:

    positive_data = (
        eligible.nlargest(
            10,
            "PositiveRatingPct"
        )
        .sort_values("PositiveRatingPct")
    )

    fig = px.bar(
        positive_data,
        x="PositiveRatingPct",
        y="Attraction",
        orientation="h",
        text_auto=".1f",
        hover_data=["TotalVisits"],
        title="Top Attractions by Positive Rating %",
        color_discrete_sequence=[PRIMARY]
    )

    fig.update_xaxes(range=[0, 100])

    show_chart(fig)


# ==========================================
# ATTRACTION DRILL-DOWN
# ==========================================

st.divider()

st.subheader("Individual Attraction Analysis")

attraction_options = (
    attraction_summary[
        ["AttractionId", "Attraction"]
    ]
    .drop_duplicates()
    .sort_values("Attraction")
)

name_lookup = (
    attraction_options
    .set_index("AttractionId")["Attraction"]
    .to_dict()
)

selected_id = st.selectbox(
    "Select an Attraction",
    options=attraction_options[
        "AttractionId"
    ].tolist(),
    format_func=lambda x: name_lookup[x]
)

selected_data = filtered[
    filtered["AttractionId"] == selected_id
].copy()

c1, c2, c3 = st.columns(3)

c1.metric(
    "Attraction Visits",
    f"{len(selected_data):,}"
)

c2.metric(
    "Average Rating",
    f"{selected_data['Rating'].mean():.2f}"
)

c3.metric(
    "Positive Rating %",
    f"{(selected_data['Rating'] >= 4).mean() * 100:.2f}%"
)


# ==========================================
# CHART 7: SELECTED ATTRACTION TREND
# ==========================================

yearly_trend = (
    selected_data.groupby("VisitYear")
    .size()
    .reset_index(name="TotalVisits")
    .sort_values("VisitYear")
)

left, right = st.columns(2)

with left:

    fig = px.line(
        yearly_trend,
        x="VisitYear",
        y="TotalVisits",
        markers=True,
        title="Annual Attraction Visit Trend",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# CHART 8: SELECTED ATTRACTION RATINGS
# ==========================================

with right:

    rating_distribution = (
        selected_data["Rating"]
        .value_counts()
        .reindex(range(1, 6), fill_value=0)
        .rename_axis("Rating")
        .reset_index(name="TotalVisits")
    )

    fig = px.bar(
        rating_distribution,
        x="Rating",
        y="TotalVisits",
        text="TotalVisits",
        title="Attraction Rating Distribution",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

st.divider()

st.subheader("Business Insights & Recommendations")

most_visited = attraction_summary.loc[
    attraction_summary["TotalVisits"].idxmax()
]

st.info(
    f"Most visited attraction: "
    f"{most_visited['Attraction']} with "
    f"{most_visited['TotalVisits']:,} visits."
)

if not eligible.empty:

    highest_rated = eligible.loc[
        eligible["AverageRating"].idxmax()
    ]

    st.success(
        f"Highest rated eligible attraction: "
        f"{highest_rated['Attraction']} with "
        f"{highest_rated['AverageRating']:.2f}/5."
    )

priority = attraction_summary[
    attraction_summary["PerformanceSegment"]
    == "Improvement Priority"
]

st.warning(
    f"{len(priority)} attractions have high "
    "recorded demand but an average rating "
    "below 4.0. Investigate visitor experience "
    "and service improvement opportunities."
)

growth = attraction_summary[
    attraction_summary["PerformanceSegment"]
    == "Growth Opportunities"
]

st.info(
    f"{len(growth)} attractions have high "
    "satisfaction but relatively low demand. "
    "Consider targeted marketing experiments."
)


# ==========================================
# PERFORMANCE SCORECARD
# ==========================================

st.divider()

st.subheader("Attraction Performance Scorecard")

scorecard = (
    attraction_summary.sort_values(
        "TotalVisits",
        ascending=False
    )
    .round(2)
)

st.dataframe(
    scorecard,
    width="stretch",
    hide_index=True
)

st.download_button(
    label="Download Attraction Performance Report",
    data=scorecard.to_csv(index=False),
    file_name="attraction_performance_report.csv",
    mime="text/csv"
)

st.caption(
    "TravelIQ | Attraction Performance Analytics"
)