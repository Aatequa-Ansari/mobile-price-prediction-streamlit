import streamlit as st
import pandas as pd
import pickle
from PIL import Image

# page configuration
st.set_page_config(page_title="Mobile Price Predictor", layout="wide")

# load model
with open("phone_price_model.pkl", "rb") as f:
    model = pickle.load(f)

# load scaler
with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# title
st.title("Mobile Phone Price Prediction")
st.write("Predict the price of a smartphone based on its specifications.")

# image
image = Image.open("phone.jpg")
st.image(image, width=300)

st.markdown("---")

# sidebar inputs
st.sidebar.header("Enter Phone Specifications")

sale = st.sidebar.slider("Sale", 0, 10000, 1000)

weight = st.sidebar.slider("Weight (grams)", 100, 700, 200)

resolution = st.sidebar.slider("Resolution", 1, 12, 5)

ppi = st.sidebar.slider("Pixel Density (PPI)", 100, 800, 300)

cpu_core = st.sidebar.slider("CPU Cores", 1, 8, 4)

cpu_freq = st.sidebar.slider("CPU Frequency (GHz)", 0.0, 3.0, 1.5)

internal_mem = st.sidebar.slider("Internal Memory (GB)", 2, 256, 64)

ram = st.sidebar.slider("RAM (GB)", 1, 12, 4)

rear_cam = st.sidebar.slider("Rear Camera (MP)", 2, 64, 12)

front_cam = st.sidebar.slider("Front Camera (MP)", 1, 32, 8)

battery = st.sidebar.slider("Battery Capacity (mAh)", 1000, 10000, 3000)

thickness = st.sidebar.slider("Thickness (mm)", 5, 15, 8)

st.markdown("---")

# prediction button
if st.button("Predict Phone Price"):

    input_data = pd.DataFrame([[
        0, sale, weight, resolution, ppi,
        cpu_core, cpu_freq, internal_mem,
        ram, rear_cam, front_cam,
        battery, thickness
    ]], columns=[
        "Product_id","Sale","weight","resoloution",
        "ppi","cpu core","cpu freq","internal mem",
        "ram","RearCam","Front_Cam",
        "battery","thickness"
    ])

    # scaling
    input_scaled = scaler.transform(input_data)

    # prediction
    prediction = model.predict(input_scaled)

    st.success(f"Predicted Phone Price: ₹ {prediction[0]:.2f}")

st.markdown("---")

# model info
st.subheader("Model Information")

st.write("""
This application predicts mobile phone prices using a trained machine learning model.

Algorithms used in the project:
- Linear Regression
- Ridge Regression
- Lasso Regression
- ElasticNet Regression

The model was trained using mobile phone specifications such as RAM, battery capacity,
CPU frequency, and camera features.
""")