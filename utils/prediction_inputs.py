import calendar
import pandas as pd
import streamlit as st


def prediction_inputs(df, include_regression=False):

    col1, col2 = st.columns(2)

    with col1:

        year = st.selectbox(
            "Visit Year",
            sorted(df["VisitYear"].dropna().unique()),
            index=df["VisitYear"].nunique() - 1
        )

        month = st.selectbox(
            "Visit Month",
            list(range(1, 13)),
            format_func=lambda x: calendar.month_name[x]
        )

        country = st.selectbox(
            "Tourist Origin Country",
            sorted(df["UserCountry"].dropna().unique())
        )

    country_data = df[df["UserCountry"] == country]

    region = country_data["UserRegion"].mode().iloc[0]

    continent = country_data["UserContinent"].mode().iloc[0]

    with col2:

        attraction = st.selectbox(
            "Select Attraction",
            sorted(df["Attraction"].dropna().unique())
        )

        attraction_data = df[
            df["Attraction"] == attraction
        ]

        attraction_type = (
            attraction_data["AttractionType"]
            .mode().iloc[0]
        )

        attraction_city = (
            attraction_data["AttractionCity"]
            .mode().iloc[0]
        )

        st.text_input(
            "Attraction Category",
            value=str(attraction_type),
            disabled=True
        )

        st.text_input(
            "Attraction City",
            value=str(attraction_city),
            disabled=True
        )

    inputs = {
        "VisitYear": int(year),
        "VisitMonth": int(month),
        "Attraction": attraction,
        "AttractionType": attraction_type,
        "UserCountry": country,
        "UserRegion": region,
        "UserContinent": continent,
        "AttractionCity": attraction_city
    }

    if include_regression:

        col3, col4 = st.columns(2)

        with col3:

            inputs["VisitMode"] = st.selectbox(
                "Visit Mode",
                sorted(df["VisitMode"].dropna().unique())
            )

        with col4:

            attraction_country = (
                attraction_data["AttractionCountry"]
                .dropna()
                .mode()
                .iloc[0]
        )

        tourist_type = (
            "Domestic"
            if str(country).strip().casefold()
            == str(attraction_country).strip().casefold()
            else "International"
        )

        inputs["TouristType"] = tourist_type

        st.text_input(
            "Tourist Type",
            value=tourist_type,
            disabled=True
        )

    return pd.DataFrame([inputs])