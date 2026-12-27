"""Streamlit UI. Run train.py first, then: streamlit run app.py"""
import joblib
import pandas as pd
import streamlit as st

model = joblib.load("house_model.joblib")
st.title("House Price Prediction")
st.caption("Linear Regression on California housing data (1990 census). Values describe a district.")

fields = {
    "longitude": ("Longitude", -122.23), "latitude": ("Latitude", 37.88),
    "housing_median_age": ("Median house age", 30.0), "total_rooms": ("Total rooms", 2000.0),
    "total_bedrooms": ("Total bedrooms", 400.0), "population": ("Population", 1200.0),
    "households": ("Households", 380.0), "median_income": ("Median income (x $10,000)", 4.0),
}
row = {key: st.number_input(label, value=value) for key, (label, value) in fields.items()}
row["ocean_proximity"] = st.selectbox(
    "Ocean proximity", ["<1H OCEAN", "INLAND", "NEAR OCEAN", "NEAR BAY", "ISLAND"])

if st.button("Predict price"):
    price = model.predict(pd.DataFrame([row]))[0]
    st.success(f"Estimated median house value: ${max(price, 0):,.0f}")
