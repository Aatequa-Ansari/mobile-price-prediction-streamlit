# 📱 Mobile Price Prediction using Machine Learning

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-red)
![Regression](https://img.shields.io/badge/Regression-Predictive%20Analytics-success)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# 📌 Project Overview

The price of a smartphone depends on several hardware and technical specifications such as RAM, internal storage, battery capacity, processor performance, camera quality, display resolution, and connectivity features. Accurately estimating the price of a mobile device helps manufacturers, retailers, and consumers make informed decisions.

This project develops an end-to-end Machine Learning Regression model that predicts the estimated price of a smartphone based on its specifications. The solution includes data preprocessing, feature engineering, model training, evaluation, and deployment through an interactive Streamlit web application. Similar mobile price prediction systems commonly use regression models trained on smartphone specification datasets. :contentReference[oaicite:0]{index=0}

---

# 🚀 Features

- 📊 End-to-End Machine Learning Pipeline
- 🧹 Data Cleaning & Preprocessing
- 📈 Exploratory Data Analysis (EDA)
- ⚙️ Feature Engineering
- 🤖 Multiple Regression Models
- 📉 Model Performance Evaluation
- 📱 Mobile Price Prediction
- 💻 Interactive Streamlit Dashboard
- ⚡ Real-Time Price Estimation

---

# 🧠 Machine Learning Workflow

```text
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Exploratory Data Analysis
   │
   ▼
Feature Engineering
   │
   ▼
Train-Test Split
   │
   ▼
Model Training
   │
   ▼
Model Evaluation
   │
   ▼
Model Deployment using Streamlit
```

---

# 📂 Project Structure

```text
Mobile-Price-Prediction-Streamlit/
│
├── app.py
├── Mobile_Price_Prediction.ipynb
├── dataset.csv
├── model.pkl
├── requirements.txt
├── README.md
└── images/
```

---

# 📊 Dataset Features

The model predicts the estimated price of a smartphone using its technical specifications.

| Feature | Description |
|----------|-------------|
| Battery Power | Battery capacity (mAh) |
| RAM | Random Access Memory |
| Internal Memory | Device storage |
| Clock Speed | Processor speed |
| Number of Cores | CPU cores |
| Front Camera | Front camera resolution |
| Primary Camera | Rear camera resolution |
| Screen Height | Display height |
| Screen Width | Display width |
| Mobile Weight | Device weight |
| Dual SIM | Dual SIM support |
| 4G / 5G | Network connectivity |
| Wi-Fi | Wi-Fi availability |
| Bluetooth | Bluetooth support |
| Touch Screen | Touch screen availability |
| Price | Target Variable |

---

# 🤖 Machine Learning Models

This project can be trained using multiple regression algorithms, including:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost (Optional)

The best-performing model is serialized and used for prediction.

---

# 📈 Model Evaluation Metrics

Model performance is evaluated using:

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

---

# 🛠️ Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

# 💻 Installation

### Clone the repository

```bash
git clone https://github.com/Aatequa-Ansari/mobile-price-prediction-streamlit.git
```

### Navigate to the project folder

```bash
cd mobile-price-prediction-streamlit
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

---



# 🎯 Future Improvements

- Hyperparameter Optimization
- Explainable AI (SHAP)
- Cloud Deployment
- Docker Support
- FastAPI Integration
- REST API Development
- Automated Model Retraining

---

# 👩‍💻 Author

## Aatequa Ansari

**AI/ML Engineer | Machine Learning | Data Science | Python Developer**

### 🔗 Connect with Me

- GitHub: https://github.com/Aatequa-Ansari


---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support is greatly appreciated!
