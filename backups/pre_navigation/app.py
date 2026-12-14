import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data

from utils.styling import (
    apply_style,
    page_header,
    style_chart,
    COLORS,
    PRIMARY
)

from utils.filters import apply_filters


st.set_page_config(
    page_title="TravelIQ | Executive Overview",
    page_icon="🌍",
    layout="wide"
)

apply_style()

page_header(
    "🌍 TravelIQ | Executive Overview",
    "Tourism Intelligence, Visitor Behaviour "
    "and Attraction Performance"
)

df = load_data()

data = apply_filters(df)

if data.empty:
    st.warning(
        "No records match the selected filters."
    )
    st.stop()


# =====================================
# KPI CALCULATIONS
# =====================================

total_visits = len(data)

unique_tourists = data["UserId"].nunique()

total_attractions = data["AttractionId"].nunique()

average_rating = data["Rating"].mean()

positive_rating = (
    data["Rating"].ge(4).mean() * 100
)

repeat_tourists = (
    data.groupby("UserId")
    .size()
    .gt(1)
    .sum()
)

repeat_percentage = (
    repeat_tourists / unique_tourists * 100
)


# =====================================
# KPI CARDS
# =====================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Visits",
    f"{total_visits:,}"
)

c2.metric(
    "Unique Tourists",
    f"{unique_tourists:,}"
)

c3.metric(
    "Total Attractions",
    f"{total_attractions:,}"
)

c4, c5, c6 = st.columns(3)

c4.metric(
    "Average Rating",
    f"{average_rating:.2f} / 5"
)

c5.metric(
    "Positive Ratings",
    f"{positive_rating:.2f}%"
)

c6.metric(
    "Repeat Tourists",
    f"{repeat_percentage:.2f}%"
)

st.divider()


# =====================================
# MONTHLY TOURISM TREND
# =====================================

monthly = (
    data.groupby(
        ["VisitYear", "VisitMonth"]
    )
    .agg(
        TotalVisits=("TransactionId", "count"),
        AverageRating=("Rating", "mean")
    )
    .reset_index()
)

monthly["VisitDate"] = pd.to_datetime(
    dict(
        year=monthly["VisitYear"],
        month=monthly["VisitMonth"],
        day=1
    )
)

monthly = monthly.sort_values("VisitDate")

fig_monthly = px.line(
    monthly,
    x="VisitDate",
    y="TotalVisits",
    markers=True,
    title="Monthly Tourism Trend",
    color_discrete_sequence=[PRIMARY],
    labels={
        "VisitDate": "Month",
        "TotalVisits": "Total Visits"
    }
)

st.plotly_chart(
    style_chart(fig_monthly),
    width="stretch"
)


# =====================================
# TOP ATTRACTIONS AND VISIT MODES
# =====================================

left, right = st.columns([1.4, 1])

top_attractions = (
    data.groupby("Attraction")
    .size()
    .reset_index(name="TotalVisits")
    .nlargest(10, "TotalVisits")
    .sort_values("TotalVisits")
)

fig_attractions = px.bar(
    top_attractions,
    x="TotalVisits",
    y="Attraction",
    orientation="h",
    text="TotalVisits",
    title="Top 10 Most Visited Attractions",
    color_discrete_sequence=[PRIMARY]
)

fig_attractions.update_traces(
    textposition="outside",
    cliponaxis=False
)

with left:

    st.plotly_chart(
        style_chart(fig_attractions, 450),
        width="stretch"
    )


mode_summary = (
    data["VisitMode"]
    .value_counts()
    .reset_index()
)

mode_summary.columns = [
    "VisitMode",
    "TotalVisits"
]

fig_mode = px.pie(
    mode_summary,
    names="VisitMode",
    values="TotalVisits",
    hole=0.55,
    title="Visit Mode Distribution",
    color_discrete_sequence=COLORS
)

fig_mode.update_traces(
    textinfo="percent"
)

with right:

    st.plotly_chart(
        style_chart(fig_mode, 450),
        width="stretch"
    )


# =====================================
# ORIGIN COUNTRIES AND RATINGS
# =====================================

left, right = st.columns(2)

country_summary = (
    data.groupby("UserCountry")
    .size()
    .reset_index(name="TotalVisits")
    .nlargest(10, "TotalVisits")
    .sort_values("TotalVisits")
)

fig_country = px.bar(
    country_summary,
    x="TotalVisits",
    y="UserCountry",
    orientation="h",
    title="Top 10 Tourist Origin Countries",
    color_discrete_sequence=[PRIMARY]
)

with left:

    st.plotly_chart(
        style_chart(fig_country),
        width="stretch"
    )


rating_summary = (
    data["Rating"]
    .value_counts()
    .sort_index()
    .reset_index()
)

rating_summary.columns = [
    "Rating",
    "TotalVisits"
]

fig_rating = px.bar(
    rating_summary,
    x="Rating",
    y="TotalVisits",
    text="TotalVisits",
    title="Tourist Rating Distribution",
    color="Rating",
    color_continuous_scale="Teal"
)

fig_rating.update_layout(
    coloraxis_showscale=False
)

with right:

    st.plotly_chart(
        style_chart(fig_rating),
        width="stretch"
    )


# =====================================
# DYNAMIC BUSINESS INSIGHTS
# =====================================

st.divider()

st.subheader("Key Business Insights")

top_name = data["Attraction"].value_counts().idxmax()

top_count = data["Attraction"].value_counts().max()

popular_mode = data["VisitMode"].value_counts().idxmax()

top_country = data["UserCountry"].value_counts().idxmax()

st.info(
    f"Most visited attraction: {top_name} "
    f"with {top_count:,} recorded visits."
)

st.info(
    f"Most popular visit mode: {popular_mode}."
)

st.info(
    f"Leading tourist origin by visits: {top_country}."
)

st.info(
    f"{positive_rating:.2f}% of recorded visits "
    f"received a rating of 4 or above."
)


# =====================================
# DOWNLOAD FILTERED DATA
# =====================================

st.divider()

st.subheader("Export Tourism Data")

st.download_button(
    label="Download Filtered Dataset",
    data=data.to_csv(index=False).encode("utf-8"),
    file_name="TravelIQ_Filtered_Data.csv",
    mime="text/csv"
)

with st.expander("View Dataset"):

    st.dataframe(
        data.head(100),
        width="stretch",
        hide_index=True
    )

st.caption(
    "TravelIQ | Tourism Experience Analytics "
    "| Python • MySQL • Machine Learning • Streamlit"
)