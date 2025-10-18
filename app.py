# app.py
import streamlit as st
import pandas as pd
import pickle

# Modeli yükle
model = pickle.load(open("car_price_model.pkl", "rb"))

st.title("🚗 Araç Fiyat Tahmini Uygulaması")

# Kullanıcıdan veri al
year = st.number_input("Model Yılı", 1990, 2025, 2015)
km_driven = st.number_input("Kilometre (km)", 0, 500000, 50000)
fuel = st.selectbox("Yakıt Türü", ["Petrol", "Diesel", "CNG", "LPG", "Electric"])
seller_type = st.selectbox("Satıcı Türü", ["Individual", "Dealer", "Trustmark Dealer"])
transmission = st.selectbox("Vites Türü", ["Manual", "Automatic"])
owner = st.selectbox("Kaçıncı Sahip", ["First Owner", "Second Owner", "Third Owner", "Fourth & Above Owner"])

# Kategorik verileri sayıya dönüştür (modelle aynı sırayla!)
mapping = {
    "Petrol": 3, "Diesel": 1, "CNG": 0, "LPG": 2, "Electric": 4,
    "Individual": 1, "Dealer": 0, "Trustmark Dealer": 2,
    "Manual": 1, "Automatic": 0,
    "First Owner": 1, "Second Owner": 3, "Third Owner": 4, "Fourth & Above Owner": 0
}

fuel = mapping[fuel]
seller_type = mapping[seller_type]
transmission = mapping[transmission]
owner = mapping[owner]

if st.button("Fiyatı Tahmin Et"):
    input_data = pd.DataFrame([[year, km_driven, fuel, seller_type, transmission, owner]],
                              columns=['year', 'km_driven', 'fuel', 'seller_type', 'transmission', 'owner'])
    prediction = model.predict(input_data)
    st.success(f"🚘 Tahmini Satış Fiyatı: {prediction[0]:,.0f} ₺")
