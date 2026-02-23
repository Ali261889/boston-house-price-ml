# 🏠 Boston House Price Prediction (Machine Learning)

This project applies multiple regression algorithms to predict house prices using the **Boston Housing dataset**.

The goal is to compare different machine learning models and select the best-performing one based on R² score.

---

## 🎯 Project Objectives

- Perform Exploratory Data Analysis (EDA)
- Train multiple regression models
- Compare model performance
- Save the best model
- Predict house prices on new data

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- KaggleHub

---

## 📂 Project Structure

---

## 📊 Exploratory Data Analysis

Main steps:

- Dataset information and statistical summary
- Distribution of house prices
- Correlation analysis
- RM vs MEDV relationship
- LSTAT vs MEDV relationship

---

## 🤖 Models Used

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor ✅ (Best)

---

## 📈 Model Performance

| Model | Train R² | Test R² |
|-------|----------|---------|
Linear Regression | 0.75 | 0.67 |
Decision Tree | 1.00 | 0.86 |
Random Forest ⭐ | 0.97 | **0.89** |

**Best model: Random Forest**

---

## 🔍 Key Insights

- More rooms → higher house price
- Higher LSTAT → lower house price
- Random Forest captured non-linear relationships better
- Linear Regression underfitted the data

---

## 🚀 How to Run This Project

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt