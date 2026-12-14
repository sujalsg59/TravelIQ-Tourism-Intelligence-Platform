
import streamlit as st


# =====================================
# GLOBAL COLOR PALETTE
# =====================================

PRIMARY = "#0F766E"

COLORS = [
    "#0F766E",
    "#38BDF8",
    "#6366F1",
    "#F59E0B",
    "#94A3B8",
    "#EC4899"
]


# =====================================
# GLOBAL APPLICATION STYLING
# =====================================

def apply_style():

    st.markdown("""
    <style>

    /* =================================
       MAIN PAGE CONTAINER
    ================================= */

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }


    /* =================================
       KPI METRIC CARDS
    ================================= */

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        box-shadow: 0px 3px 10px
                    rgba(0,0,0,0.04);
    }

    [data-testid="stMetricValue"] {
        color: #0F766E;
        font-weight: 700;
        font-size: 28px;
    }

    [data-testid="stMetricLabel"] {
        color: #475569;
    }


    /* =================================
       PAGE HEADINGS
    ================================= */

    h1, h2, h3 {
        color: #102A43;
    }


    /* =================================
       SIDEBAR BACKGROUND
    ================================= */

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
    }


    /* =================================
       COMPACT SIDEBAR SPACING
    ================================= */

    [data-testid="stSidebar"]
    [data-testid="stVerticalBlock"] {
        gap: 0.6rem;
    }

    [data-testid="stSidebar"] hr {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }


    /* =================================
       CUSTOM NAVIGATION LINKS
    ================================= */

    [data-testid="stPageLink"] a {
        border-radius: 8px;
        padding: 8px 10px;
    }

    [data-testid="stPageLink"] a:hover {
        background-color: #E0F2F1;
    }

    [data-testid="stPageLink"] a[aria-current="page"] {
        background-color: #DDEFEA;
        color: #0F766E;
        font-weight: 600;
    }


    /* =================================
       MAIN PAGE DIVIDER SPACING
    ================================= */

    [data-testid="stMain"] hr {
        margin-top: 0.8rem;
        margin-bottom: 0.8rem;
    }

    </style>
    """, unsafe_allow_html=True)


# =====================================
# REUSABLE PAGE HEADER
# =====================================

def page_header(title, subtitle):

    st.title(title)

    st.caption(subtitle)

    st.divider()


# =====================================
# GLOBAL PLOTLY CHART STYLING
# =====================================

def style_chart(fig, height=380):

    fig.update_layout(
        template="plotly_white",

        height=height,

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        paper_bgcolor="#FFFFFF",

        plot_bgcolor="#FFFFFF",

        font=dict(
            color="#102A43",
            size=13
        ),

        legend_title_text=""
    )

    return fig
