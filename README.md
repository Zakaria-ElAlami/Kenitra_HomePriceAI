# 🏠 Kenitra HomePrice AI

**Kenitra HomePrice AI** is a full-stack data science application that estimates real estate values in the Gharb region (Kenitra, Mehdia, Rabat) using Machine Learning. It features a multi-page dashboard for price prediction, market trend analysis, and data visualization.

---

## 🚀 Key Features

* **🤖 AI-Powered Valuation:** Uses a **Random Forest Regressor** to predict property prices based on surface area, location, and amenities with 94% accuracy (on synthetic test data).
* **📊 Interactive Market Dashboard:** Visualizes real estate trends, price-per-m² heatmaps, and correlation charts using interactive Streamlit widgets.
* **📍 Localized Context:** Specifically tuned for neighborhoods like Maamora, Bir Rami, and Val Fleuri.
* **sResponsive Design:** Features a custom CSS-styled interface with a multi-page navigation structure.

## 🛠️ Tech Stack

* **Core Logic:** Python 3.11
* **Machine Learning:** Scikit-Learn (Random Forest), Pickle (Model Serialization)
* **Data Processing:** Pandas, NumPy
* **Frontend:** Streamlit, Custom CSS3
* **Visualization:** Streamlit Charts (Bar, Scatter, Metrics)

## 📦 Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YourUsername/Kenitra_HomePriceAI.git](https://github.com/YourUsername/Kenitra_HomePriceAI.git)
    cd Kenitra_HomePriceAI
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    source venv/Scripts/activate  # Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Generate the Model** (Optional - model is pre-trained)
    ```bash
    python train_model.py
    ```

5.  **Run the Application**
    ```bash
    python -m streamlit run app.py
    ```

## 🧠 How It Works

1.  **Data Generation:** The `trainModel.py` script generates a synthetic dataset of 5,000 properties reflecting real-world market rules (e.g., depreciation by age, premiums for "Centre Ville").
2.  **Training:** A **Random Forest Regressor** (`n_estimators=100`) is trained on features including neighborhood (One-Hot Encoded), surface area, rooms, and garage availability.
3.  **Inference:** The trained model is serialized using `pickle`. When a user inputs data in the frontend, the model is deserialized to predict the price instantly.
4.  **Visualization:** The "Insights" page regenerates data on-the-fly to create live charts showing market volatility and correlations.

## ⚠️ Disclaimer
This project is for educational and portfolio purposes. The data used for training is synthetic and simulates the Kenitra real estate market logic, but does not reflect actual historical transaction data.

---

**Developed by Zakaria El Alami**
*Ibn Tofail University - 3rd Year AI Student*