
import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("house_model.pkl", "rb"))

st.title("🏠 House Price Prediction")

area = st.number_input("Area (sq ft)", min_value=500)

bedrooms = st.number_input("Bedrooms", min_value=1)

bathrooms = st.number_input("Bathrooms", min_value=1)

floors = st.number_input("Floors", min_value=1)

parking = st.number_input("Parking Spaces", min_value=0)

if st.button("Predict Price"):

    features = np.array([
        [
            area,
            bedrooms,
            bathrooms,
            floors,
            parking
        ]
    ])

    prediction = model.predict(features)

    st.success(
        f"Estimated House Price: ₹ {prediction[0]:,.0f}"
    )