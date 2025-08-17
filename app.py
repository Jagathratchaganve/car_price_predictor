# app.py
import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("model/car_price_model.pkl")

st.set_page_config(page_title="Car Price Predictor", layout="wide")
st.title("🚘 Car Price Predictor (New & Used Vehicles)")
st.markdown("Fill all the details below to predict the **expected selling price**:")

with st.form("car_form"):
    col1, col2 = st.columns(2)

    with col1:
        brand = st.selectbox("Brand", ['Maruti', 'Hyundai', 'Ford', 'Toyota', 'Honda', 'Mahindra', 'Tata', 'Chevrolet', 'Renault', 'Volkswagen', 'Nissan', 'Skoda', 'Datsun', 'Fiat', 'Mitsubishi', 'Mini', 'BMW', 'Mercedes-Benz', 'Audi', 'Jaguar', 'Land', 'Volvo', 'Jeep', 'ISUZU', 'Force', 'Ambassador', 'Ashok'])
        model_name = st.text_input("Model")
        vehicle_age = st.number_input("Vehicle Age (Years)", 0, 30, step=1)
        km_driven = st.number_input("Kilometers Driven", 0, 500000, step=500)
        seller_type = st.selectbox("Seller Type", ['Individual', 'Dealer', 'Trustmark Dealer'])

    with col2:
        fuel_type = st.selectbox("Fuel Type", ['Petrol', 'Diesel', 'CNG', 'LPG', 'Electric'])
        transmission_type = st.selectbox("Transmission Type", ['Manual', 'Automatic'])
        mileage = st.number_input("Mileage (km/l)", 0.0, 50.0, step=0.1)
        engine = st.number_input("Engine (CC)", 500, 6000, step=10)
        max_power = st.number_input("Max Power (BHP)", 20.0, 600.0, step=0.5)
        seats = st.number_input("Number of Seats", 2, 10, step=1)

    submit = st.form_submit_button("Predict Price")

    if submit:
        input_data = pd.DataFrame([{
            "brand": brand,
            "model": model_name,
            "vehicle_age": vehicle_age,
            "km_driven": km_driven,
            "seller_type": seller_type,
            "fuel_type": fuel_type,
            "transmission_type": transmission_type,
            "mileage": mileage,
            "engine": engine,
            "max_power": max_power,
            "seats": seats
        }])
        prediction = model.predict(input_data)[0]
        st.success(f"💰 Estimated Price: ₹ {int(prediction):,}")
