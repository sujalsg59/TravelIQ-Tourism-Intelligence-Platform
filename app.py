
import streamlit as st

from utils.data_loader import load_data
from utils.styling import apply_style


# =====================================
# APPLICATION CONFIGURATION
# =====================================

st.set_page_config(
    page_title="TravelIQ",
    page_icon="\U0001F30D",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_style()


# =====================================
# SIDEBAR BRANDING
# =====================================

with st.sidebar:

    st.markdown("""
        <div class="brand-container">
            <div class="brand-icon">
                &#127760;
            </div>
            <div>
                <div class="brand-title">
                    TravelIQ
                </div>
                <div class="brand-subtitle">
                    Tourism Intelligence Platform
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()


# =====================================
# BUSINESS ANALYTICS PAGES
# =====================================

overview = st.Page(
    "pages/00_Executive_Overview.py",
    title="Executive Overview",
    icon=":material/dashboard:",
    default=True
)

tourism = st.Page(
    "pages/01_Tourism_Analytics.py",
    title="Tourism Analytics",
    icon=":material/monitoring:"
)

attractions = st.Page(
    "pages/02_Attraction_Performance.py",
    title="Attraction Performance",
    icon=":material/location_on:"
)


# =====================================
# PREDICTIVE INTELLIGENCE PAGES
# =====================================

rating = st.Page(
    "pages/03_Rating_Prediction.py",
    title="Rating Prediction",
    icon=":material/star:"
)

visit_mode = st.Page(
    "pages/04_Visit_Mode_Prediction.py",
    title="Visit Mode Prediction",
    icon=":material/groups:"
)

recommendations = st.Page(
    "pages/05_Recommendations.py",
    title="Recommendations",
    icon=":material/explore:"
)


# =====================================
# MODEL EVALUATION PAGE
# =====================================

performance = st.Page(
    "pages/06_Model_Performance.py",
    title="Model Performance",
    icon=":material/bar_chart:"
)


# =====================================
# GROUPED NAVIGATION
# =====================================

navigation = st.navigation(
    {
        "Business Analytics": [
            overview,
            tourism,
            attractions
        ],

        "Predictive Intelligence": [
            rating,
            visit_mode,
            recommendations
        ],

        "Model Evaluation": [
            performance
        ]
    },
    position = "hidden"
)

with st.sidebar:

    st.caption("BUSINESS ANALYTICS")

    st.page_link(overview)
    st.page_link(tourism)
    st.page_link(attractions)

    st.caption("PREDICTIVE INTELLIGENCE")

    st.page_link(rating)
    st.page_link(visit_mode)
    st.page_link(recommendations)

    st.caption("MODEL EVALUATION")

    st.page_link(performance)


# =====================================
# SIDEBAR DATASET SUMMARY
# =====================================

df = load_data()

with st.sidebar:

    st.divider()

    st.caption("DATASET OVERVIEW")

    col1, col2 = st.columns(2)

    col1.metric(
        "Visits",
        f"{len(df):,}"
    )

    col2.metric(
        "Tourists",
        f"{df['UserId'].nunique():,}"
    )

    st.caption(
        f"{df['AttractionId'].nunique()} attractions | "
        f"{df['VisitYear'].min()} - "
        f"{df['VisitYear'].max()}"
    )


# =====================================
# RUN SELECTED PAGE
# =====================================

navigation.run()


# =====================================
# SIDEBAR FOOTER
# =====================================

with st.sidebar:

    st.divider()

    st.markdown("""
        <div class="sidebar-footer">
            <b>TravelIQ v1.0</b><br>
            Tourism Experience Analytics<br><br>
            Python | MySQL | Machine Learning<br>
            Powered by Streamlit
        </div>
    """, unsafe_allow_html=True)
