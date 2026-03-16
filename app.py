import streamlit as st
import pickle
import numpy as np

st.title("🏠 House Price Estimator")
st.divider()

col1, col2 = st.columns(2)

with col1:
    longitude          = st.number_input("Longitude",            value=-122.0)
    housing_median_age = st.number_input("Housing Median Age",   min_value=0, value=20)
    total_bedrooms     = st.number_input("Total Bedrooms",        min_value=0, value=500)
    households         = st.number_input("Households",            min_value=0, value=500)
    bedroom_ratio      = st.number_input("Bedroom Ratio",         value=0.2)

with col2:
    latitude           = st.number_input("Latitude",             value=37.5)
    total_rooms        = st.number_input("Total Rooms (log)",     value=6.5)
    population         = st.number_input("Population",            min_value=0, value=1000)
    median_income      = st.number_input("Median Income",         value=3.0)
    household_rooms    = st.number_input("Household Rooms",       value=5.0)

st.divider()

if st.button("Estimate Price", use_container_width=True, type="primary"):
    model = pickle.load(open("house_model.pkl", "rb"))
    features = np.array([[longitude, latitude, housing_median_age, total_rooms,
                          total_bedrooms, population, households, median_income,
                          bedroom_ratio, household_rooms]])
    price = model.predict(features)[0]
    st.success(f"### Estimated Price: **${price:,.0f}**")
