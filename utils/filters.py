import streamlit as st


def apply_filters(df):

    st.sidebar.header("Dashboard Filters")

    # Visit Year Filter
    years = sorted(
        df["VisitYear"].dropna().unique()
    )

    selected_years = st.sidebar.multiselect(
        "Visit Year",
        options=years,
        default=years
    )

    # Visit Mode Filter
    modes = sorted(
        df["VisitMode"].dropna().unique()
    )

    selected_modes = st.sidebar.multiselect(
        "Visit Mode",
        options=modes,
        default=modes
    )

    # Tourist Origin Country Filter
    countries = sorted(
        df["UserCountry"].dropna().unique()
    )

    selected_countries = st.sidebar.multiselect(
        "Tourist Origin Country",
        options=countries,
        default=[]
    )

    # Attraction Category Filter
    categories = sorted(
        df["AttractionType"].dropna().unique()
    )

    selected_categories = st.sidebar.multiselect(
        "Attraction Category",
        options=categories,
        default=[]
    )

    # Apply Year and Visit Mode Filters
    filtered = df[
        df["VisitYear"].isin(selected_years)
        &
        df["VisitMode"].isin(selected_modes)
    ].copy()

    # Apply Country Filter
    if selected_countries:

        filtered = filtered[
            filtered["UserCountry"].isin(
                selected_countries
            )
        ]

    # Apply Category Filter
    if selected_categories:

        filtered = filtered[
            filtered["AttractionType"].isin(
                selected_categories
            )
        ]

    st.sidebar.divider()

    st.sidebar.metric(
        "Filtered Visits",
        f"{len(filtered):,}"
    )

    return filtered