import streamlit as st
import pandas as pd
import pickle

# Load model
with open("laptop_price_model_tree.pkl", "rb") as f:
    model = pickle.load(f)

st.title("💻 Laptop Price Prediction")

st.write("Enter laptop specifications:")

# ── Inputs ───────────────────────────────
Inches = st.number_input("Screen Size (Inches)")
RAM_GB = st.number_input("RAM (GB)")
CPU_GHz = st.number_input("CPU Speed (GHz)")
Weight_kg = st.number_input("Weight (kg)")
Screen_Pixels = st.number_input("Screen Pixels")
Storage_GB = st.number_input("Storage (GB)")

Has_IPS = st.selectbox("IPS Display", [0, 1])
Has_Touch = st.selectbox("Touch Screen", [0, 1])

Company = st.selectbox("Company", ["Dell", "HP", "Lenovo", "Apple", "Asus", "Acer",
                                    "MSI", "Toshiba", "Samsung", "Razer", "Huawei",
                                    "Xiaomi", "Google", "Mediacom", "Microsoft",
                                    "Vero", "Chuwi", "Fujitsu", "LG"])
TypeName = st.selectbox("Type", ["Notebook", "Ultrabook", "Gaming",
                                  "2 in 1 Convertible", "Workstation", "Netbook"])
CPU_Brand = st.selectbox("CPU Brand", ["Intel", "AMD", "Samsung", "Other"])
GPU_Brand = st.selectbox("GPU Brand", ["Intel", "Nvidia", "AMD", "Other"])
Storage_Type = st.selectbox("Storage Type", ["SSD", "HDD", "Hybrid", "Other"])
OpSys = st.selectbox("Operating System", ["Windows", "Mac", "Linux",
                                           "Chrome OS", "No OS"])

# ── Predict ─────────────────────────────
if st.button("Predict Price"):
    input_data = pd.DataFrame([{
        "Inches": Inches,
        "RAM_GB": RAM_GB,
        "CPU_GHz": CPU_GHz,
        "Weight_kg": Weight_kg,
        "Screen_Pixels": Screen_Pixels,
        "Storage_GB": Storage_GB,
        "Has_IPS": Has_IPS,
        "Has_Touch": Has_Touch,
        "Company": Company,
        "TypeName": TypeName,
        "CPU_Brand": CPU_Brand,
        "GPU_Brand": GPU_Brand,
        "Storage_Type": Storage_Type,
        "OpSys": OpSys
    }])

    prediction = model.predict(input_data)[0]

    st.success(f"💰 Predicted Price: {prediction:.2f}")
