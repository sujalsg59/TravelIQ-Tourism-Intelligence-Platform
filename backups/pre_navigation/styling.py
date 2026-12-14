import streamlit as st

PRIMARY = "#0F766E"

COLORS = [
    "#0F766E",
    "#38BDF8",
    "#6366F1",
    "#F59E0B",
    "#94A3B8",
    "#EC4899"
]


def apply_style():

    st.markdown("""
    <style>

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }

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

    h1, h2, h3 {
        color: #102A43;
    }

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
    }

    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle):

    st.title(title)
    st.caption(subtitle)
    st.divider()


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