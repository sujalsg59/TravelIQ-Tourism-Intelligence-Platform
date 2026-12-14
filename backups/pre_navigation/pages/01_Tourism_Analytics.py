import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data
from utils.filters import apply_filters
from utils.styling import apply_style


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TravelIQ | Tourism Analytics",
    page_icon="🌍",
    layout="wide"
)

apply_style()

PRIMARY = "#0F766E"

COLORS = [
    "#0F766E",
    "#38BDF8",
    "#6366F1",
    "#F59E0B",
    "#94A3B8",
    "#EC4899"
]


# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

filtered = apply_filters(df)

st.title("🌍 Tourism & Customer Analytics")

st.caption(
    "Understanding Tourist Demographics, "
    "Travel Behaviour and Seasonal Demand"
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
        height=400,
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
# KPI CALCULATIONS
# ==========================================

total_visits = len(filtered)

unique_tourists = filtered["UserId"].nunique()

origin_countries = filtered.loc[
    ~filtered["UserCountry"].isin(
        ["Unknown", "Unknown Country", "-", ""]
    ),
    "UserCountry"
].nunique()

average_rating = filtered["Rating"].mean()

user_visits = filtered.groupby("UserId").size()

repeat_tourists = (user_visits > 1).sum()

single_visit_tourists = (user_visits == 1).sum()

repeat_rate = (
    repeat_tourists / unique_tourists * 100
    if unique_tourists else 0
)


# ==========================================
# KPI CARDS
# ==========================================

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Total Visits",
    f"{total_visits:,}"
)

c2.metric(
    "Unique Tourists",
    f"{unique_tourists:,}"
)

c3.metric(
    "Origin Countries",
    f"{origin_countries:,}"
)

c4.metric(
    "Repeat Tourists",
    f"{repeat_rate:.2f}%"
)

c5.metric(
    "Average Rating",
    f"{average_rating:.2f} / 5"
)

st.divider()


# ==========================================
# CHART 1: GLOBAL TOURIST ORIGIN MAP
# ==========================================

country_data = (
    filtered.groupby("UserCountry")
    .agg(
        TotalVisits=("UserId", "size"),
        UniqueTourists=("UserId", "nunique"),
        AverageRating=("Rating", "mean")
    )
    .reset_index()
)

country_data = country_data[
    ~country_data["UserCountry"].isin(
        ["Unknown", "Unknown Country", "-", ""]
    )
]

fig = px.choropleth(
    country_data,
    locations="UserCountry",
    locationmode="country names",
    color="TotalVisits",
    hover_name="UserCountry",
    hover_data={
        "UniqueTourists": True,
        "AverageRating": ":.2f"
    },
    color_continuous_scale="Teal",
    title="Global Tourist Origin Distribution"
)

fig.update_geos(
    showframe=False,
    showcoastlines=True,
    projection_type="natural earth"
)

show_chart(fig)

st.caption(
    "Map represents tourist origin countries, "
    "not attraction destinations. Unrecognized "
    "country names may not appear on the map."
)


# ==========================================
# CHART 2: CONTINENT ANALYSIS
# ==========================================

continent_data = (
    filtered.groupby("UserContinent")
    .agg(
        TotalVisits=("UserId", "size"),
        UniqueTourists=("UserId", "nunique")
    )
    .reset_index()
    .sort_values(
        "UniqueTourists",
        ascending=True
    )
)

left, right = st.columns(2)

with left:

    fig = px.bar(
        continent_data,
        x="UniqueTourists",
        y="UserContinent",
        orientation="h",
        text="UniqueTourists",
        title="Unique Tourists by Continent",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# CHART 3: TOP ORIGIN COUNTRIES
# ==========================================

with right:

    top_countries = (
        country_data.nlargest(
            10,
            "UniqueTourists"
        )
        .sort_values("UniqueTourists")
    )

    fig = px.bar(
        top_countries,
        x="UniqueTourists",
        y="UserCountry",
        orientation="h",
        text="UniqueTourists",
        title="Top 10 Tourist Origin Countries",
        color_discrete_sequence=[PRIMARY]
    )

    show_chart(fig)


# ==========================================
# CHART 4: MONTHLY SEASONALITY
# ==========================================

month_names = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

monthly_data = (
    filtered.groupby("VisitMonth")
    .size()
    .reindex(range(1, 13), fill_value=0)
    .reset_index(name="TotalVisits")
)

monthly_data["Month"] = (
    monthly_data["VisitMonth"]
    .map(dict(enumerate(month_names, 1)))
)

fig = px.line(
    monthly_data,
    x="Month",
    y="TotalVisits",
    markers=True,
    title="Monthly Tourism Seasonality",
    color_discrete_sequence=[PRIMARY]
)

fig.update_traces(
    line=dict(width=3)
)

show_chart(fig)


# ==========================================
# CHART 5: VISIT MODE BY CONTINENT
# ==========================================

mode_continent = (
    filtered.groupby(
        ["UserContinent", "VisitMode"]
    )
    .size()
    .reset_index(name="TotalVisits")
)

fig = px.bar(
    mode_continent,
    x="UserContinent",
    y="TotalVisits",
    color="VisitMode",
    barmode="stack",
    title="Visit Mode Distribution by Continent",
    color_discrete_sequence=COLORS
)

show_chart(fig)


# ==========================================
# CHART 6: REPEAT TOURIST ANALYSIS
# ==========================================

left, right = st.columns(2)

with left:

    repeat_data = pd.DataFrame({
        "TouristSegment": [
            "Single-Visit Tourists",
            "Repeat Tourists"
        ],
        "Tourists": [
            single_visit_tourists,
            repeat_tourists
        ]
    })

    fig = px.pie(
        repeat_data,
        names="TouristSegment",
        values="Tourists",
        hole=0.55,
        title="Single-Visit vs Repeat Tourists",
        color_discrete_sequence=[
            PRIMARY,
            "#38BDF8"
        ]
    )

    show_chart(fig)


# ==========================================
# CHART 7: RATING BY VISIT MODE
# ==========================================

with right:

    rating_mode = (
        filtered.groupby("VisitMode")
        .agg(
            AverageRating=("Rating", "mean"),
            TotalVisits=("UserId", "size")
        )
        .reset_index()
        .sort_values(
            "AverageRating",
            ascending=False
        )
    )

    fig = px.bar(
        rating_mode,
        x="VisitMode",
        y="AverageRating",
        text_auto=".2f",
        hover_data=["TotalVisits"],
        title="Average Rating by Visit Mode",
        color="AverageRating",
        color_continuous_scale="Teal"
    )

    fig.update_yaxes(range=[0, 5])

    fig.update_layout(
        coloraxis_showscale=False
    )

    show_chart(fig)


# ==========================================
# CHART 8: VISIT MODE PREFERENCES
# ==========================================

preference_data = (
    filtered.groupby(
        ["VisitMode", "AttractionType"]
    )
    .size()
    .unstack(fill_value=0)
)

fig = px.imshow(
    preference_data,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Teal",
    title="Attraction Preferences by Visit Mode",
    labels={
        "x": "Attraction Category",
        "y": "Visit Mode",
        "color": "Visits"
    }
)

show_chart(fig)


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

st.divider()

st.subheader("Key Customer Behaviour Insights")

peak_month = monthly_data.loc[
    monthly_data["TotalVisits"].idxmax(),
    "Month"
]

popular_mode = (
    filtered["VisitMode"]
    .value_counts()
    .idxmax()
)

st.info(
    f"Peak recorded tourism month: {peak_month}."
)

st.info(
    f"Most popular visit mode: {popular_mode}."
)

st.info(
    f"{repeat_rate:.2f}% of tourists have "
    "multiple recorded visits within the "
    "selected data."
)

if not country_data.empty:

    leading_country = country_data.loc[
        country_data["TotalVisits"].idxmax(),
        "UserCountry"
    ]

    st.info(
        f"Leading tourist origin by visits: "
        f"{leading_country}."
    )

st.caption(
    "Repeat tourists are calculated within the "
    "selected records. Monthly seasonality is "
    "based on pooled historical visit counts."
)


# ==========================================
# DATA EXPORT
# ==========================================

st.divider()

st.subheader("Tourist Origin Summary")

st.dataframe(
    country_data.sort_values(
        "TotalVisits",
        ascending=False
    ),
    width="stretch",
    hide_index=True
)

st.download_button(
    label="Download Tourism Analytics Report",
    data=country_data.to_csv(index=False),
    file_name="tourism_analytics_report.csv",
    mime="text/csv"
)

st.caption(
    "TravelIQ | Tourism Experience Analytics"
)