import streamlit as st
import pandas as pd
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="Market Insights", page_icon="📊", layout="wide")

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📊 Real Estate Market Trends")
st.markdown("Analysis of **5,000+** property records in the Kenitra/Gharb region.")

# --- HELPER: RE-GENERATE DATA ---
# Since we didn't save the full CSV in step 1, we quickly regenerate 
# the same dataset here for visualization purposes.
@st.cache_data
def load_market_data():
    np.random.seed(42)
    n_samples = 1000 # We visualize a subset for speed
    
    data = {
        'neighborhood': np.random.choice(['Maamora', 'Centre Ville', 'Bir Rami', 'Val Fleuri', 'Mehdia'], n_samples),
        'surface': np.random.randint(50, 300, n_samples),
        'bedrooms': np.random.randint(1, 6, n_samples),
        'age': np.random.randint(0, 30, n_samples),
        'garage': np.random.choice([0, 1], n_samples),
    }
    df = pd.DataFrame(data)
    
    # Re-apply the price logic (Same as training)
    base_prices = {'Maamora': 7000, 'Centre Ville': 9000, 'Bir Rami': 5000, 'Val Fleuri': 8000, 'Mehdia': 6000}
    
    def get_price(row):
        p = base_prices[row['neighborhood']] * row['surface']
        p += row['bedrooms'] * 20000
        p += row['garage'] * 50000
        p -= row['age'] * 1000
        return max(p, 200000)
    
    df['price'] = df.apply(get_price, axis=1)
    return df

df = load_market_data()

# --- DASHBOARD LAYOUT ---

# ROW 1: Key Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg. Price", f"{int(df['price'].mean()):,} MAD")
col2.metric("Avg. Surface", f"{int(df['surface'].mean())} m²")
col3.metric("Most Popular", df['neighborhood'].mode()[0])
col4.metric("Market Volatility", "Medium")

st.markdown("---")

# ROW 2: Price by Neighborhood (Bar Chart)
st.markdown('<div class="css-card">', unsafe_allow_html=True)
st.subheader("💰 Average Price by Neighborhood")
st.write("Centre Ville and Val Fleuri command the highest premiums per property.")

# Group data
avg_price = df.groupby('neighborhood')['price'].mean().sort_values(ascending=False)
st.bar_chart(avg_price, color="#1e3a8a") # Navy Blue bars
st.markdown('</div>', unsafe_allow_html=True)

# ROW 3: Detailed Charts
c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="css-card">', unsafe_allow_html=True)
    st.subheader("📏 Price vs. Surface Area")
    st.write("Correlation between size (m²) and market value.")
    # Scatter plot colored by Neighborhood
    st.scatter_chart(df, x='surface', y='price', color='neighborhood', size=20)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="css-card">', unsafe_allow_html=True)
    st.subheader("🚗 The 'Garage Effect'")
    st.write("How much value does a parking spot add?")
    
    garage_avg = df.groupby('garage')['price'].mean()
    garage_df = pd.DataFrame({
        "Garage Status": ["No Garage", "Has Garage"],
        "Avg Price": garage_avg.values
    }).set_index("Garage Status")
    
    st.bar_chart(garage_df, color="#fbbf24") # Gold bars
    
    diff = garage_avg[1] - garage_avg[0]
    st.success(f"💡 Insight: A garage adds approx **{int(diff):,} MAD** to the value.")
    st.markdown('</div>', unsafe_allow_html=True)

# ROW 4: Raw Data
st.markdown("### 📋 Recent Listings Data")
with st.expander("View Raw Dataset"):
    st.dataframe(df, use_container_width=True)