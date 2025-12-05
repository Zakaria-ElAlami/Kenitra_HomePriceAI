# train_model.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1. GENERATE REALISTIC DATA (Kenitra/Rabat Context)
np.random.seed(42)
n_samples = 5000

data = {
    'neighborhood': np.random.choice(['Maamora', 'Centre Ville', 'Bir Rami', 'Val Fleuri', 'Mehdia'], n_samples),
    'surface': np.random.randint(50, 300, n_samples), # Square meters
    'bedrooms': np.random.randint(1, 6, n_samples),
    'age': np.random.randint(0, 30, n_samples), # Years old
    'garage': np.random.choice([0, 1], n_samples), # 0=No, 1=Yes
}

df = pd.DataFrame(data)

# 2. CREATE PRICE FORMULA (To make the AI learn a pattern)
# Base price per m² varies by neighborhood
base_prices = {'Maamora': 7000, 'Centre Ville': 9000, 'Bir Rami': 5000, 'Val Fleuri': 8000, 'Mehdia': 6000}

def calculate_price(row):
    price_per_m = base_prices[row['neighborhood']]
    total = row['surface'] * price_per_m
    # Add value for extra rooms/garage
    total += row['bedrooms'] * 20000
    total += row['garage'] * 50000
    # Remove value for age (depreciation)
    total -= row['age'] * 1000
    # Add some random noise (market fluctuation)
    total += np.random.randint(-50000, 50000)
    return max(total, 200000) # Minimum price 200k

df['price'] = df.apply(calculate_price, axis=1)

# 3. TRAIN THE MODEL
print("Training AI Model...")
X = df.drop('price', axis=1)
y = df['price']

# Convert text neighborhood to numbers (One Hot Encoding)
X = pd.get_dummies(X, columns=['neighborhood'], drop_first=False)

model = RandomForestRegressor(n_estimators=100)
model.fit(X, y)

# 4. SAVE THE BRAIN
with open('house_model.pkl', 'wb') as f:
    pickle.dump(model, f)

# Save columns so we know the order later
with open('model_columns.pkl', 'wb') as f:
    pickle.dump(X.columns.tolist(), f)

print("✅ Model trained and saved as 'house_model.pkl'")