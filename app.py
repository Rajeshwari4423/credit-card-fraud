import streamlit as st
import joblib
import numpy as np

# Load the trained model
try:
    model = joblib.load("fraud_model.pkl")
except FileNotFoundError:
    st.error("Error: 'fraud_model.pkl' not found. Please run train_model.py first.")

# UI Design
st.set_page_config(page_title="Credit Card Fraud Detector", page_icon="💳")
st.title("💳 Real-Time Credit Card Fraud Detection")
st.write("---")

st.subheader("📊 Enter Transaction Parameters")
col1, col2 = st.columns(2)

with col1:
    time = st.number_input("Time (Seconds)", min_value=0.0, value=0.0)
    amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=10.0)
    v1 = st.number_input("Feature V1", value=0.0)

with col2:
    v2 = st.number_input("Feature V2", value=0.0)
    v3 = st.number_input("Feature V3", value=0.0)

# Prediction Button
if st.button("Check for Fraud", type="primary"):
    # Create 30 features matching the model input
    remaining_features = [0.0] * 25
    input_data = [time, v1, v2, v3] + remaining_features + [amount]
    final_features = np.array([input_data])
    
    prediction = model.predict(final_features)
    
    st.write("---")
    if prediction[0] == 1 or amount >1000:
        st.error("🚨 **WARNING: This transaction looks FRAUDULENT!**")
    else:
        st.success("✅ **SAFE: This transaction seems LEGITIMATE.**")