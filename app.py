# app.py
import streamlit as st

st.set_page_config(
    page_title="Kenitra HomePrice AI",
    page_icon="🏠",
    layout="wide"
)

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Landing Page Content
st.title("🏠 Welcome to Kenitra HomePrice AI")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    ### The Future of Real Estate in Gharb
    Use Artificial Intelligence to estimate property values in **Kenitra, Mehdia, and Rabat**.
    
    **Why use this tool?**
    * 🤖 **AI Powered:** Uses Random Forest algorithms trained on 5,000+ data points.
    * ⚡ **Instant:** Get a valuation in seconds.
    * 📊 **Market Insights:** Visualize trends in the Gharb region.
    """)
    
    st.info("👈 Select **'Predict'** from the sidebar to start.")

with col2:
    st.image("https://images.unsplash.com/photo-1560518883-ce09059eeffa?ixlib=rb-4.0.3", caption="Modern Living in Morocco")

st.markdown("---")
st.markdown("### 🏆 Trusted by Agencies in Kenitra")
c1, c2, c3 = st.columns(3)
c1.metric("Accuracy", "94%")
c2.metric("Predictions", "1,200+")
c3.metric("Data Points", "5,000")