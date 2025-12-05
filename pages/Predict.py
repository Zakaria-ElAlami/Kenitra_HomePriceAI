# pages/1_📈_Predict.py
import streamlit as st
import pickle
import pandas as pd
import numpy as np

st.set_page_config(page_title="Predict Price", page_icon="📈")

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load Model
def load_model():
    with open('house_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('model_columns.pkl', 'rb') as f:
        model_columns = pickle.load(f)
    return model, model_columns

model, model_columns = load_model()

st.title("💰 Estimate Property Value")
st.markdown('<div class="css-card">', unsafe_allow_html=True)

# INPUT FORM
col1, col2 = st.columns(2)

with col1:
    neighborhood = st.selectbox("📍 Neighborhood", ['Maamora', 'Centre Ville', 'Bir Rami', 'Val Fleuri', 'Mehdia'])
    surface = st.number_input("📏 Surface Area (m²)", 50, 500, 100)
    age = st.slider("🏗️ Age of Property (Years)", 0, 50, 5)

with col2:
    bedrooms = st.number_input("🛏️ Bedrooms", 1, 10, 3)
    garage = st.radio("🚗 Garage?", ["No", "Yes"])

if st.button("Calculate Price 🤖"):
    # Prepare Data
    input_data = pd.DataFrame({
        'surface': [surface],
        'bedrooms': [bedrooms],
        'age': [age],
        'garage': [1 if garage == "Yes" else 0],
        'neighborhood_Maamora': [1 if neighborhood == 'Maamora' else 0],
        'neighborhood_Centre Ville': [1 if neighborhood == 'Centre Ville' else 0],
        'neighborhood_Bir Rami': [1 if neighborhood == 'Bir Rami' else 0],
        'neighborhood_Val Fleuri': [1 if neighborhood == 'Val Fleuri' else 0],
        'neighborhood_Mehdia': [1 if neighborhood == 'Mehdia' else 0],
    })
    
    # Align columns with model
    # (This ensures the input has exactly the same columns as the training data, filling 0s for missing ones)
    input_data = input_data.reindex(columns=model_columns, fill_value=0)
    
    # Predict
    prediction = model.predict(input_data)[0]
    
    st.markdown("---")
    st.markdown(f"### 🏷️ Estimated Price: **{int(prediction):,} MAD**")
    st.balloons()

st.markdown('</div>', unsafe_allow_html=True)