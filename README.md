# Boston House Price Prediction (Linear Regression)

A beginner-friendly machine learning project using the Boston Housing dataset.  
Goal: predict house prices (`MEDV`) using two features:
- `RM` (average number of rooms)
- `LSTAT` (lower status population percentage)

## Project Structure
house_price_project/
├── data/
│   └── boston.csv
├── house_download.py
├── eda.py
├── train_model.py
├── requirements.txt
└── .gitignore

## Setup
Install dependencies:
pip install -r requirements.txt

## Run
1) Download dataset:
python house_download.py

2) Run EDA:
python eda.py

3) Train and evaluate model:
python train_model.py

## Output
- EDA plots (distribution and feature relationships)
- Multiple Linear Regression model
- Train/Test R² evaluation
- Actual vs Predicted plot (test set)

## Notes
- `MEDV` is measured in **$1000s**.
- This project uses a simple baseline model (Linear Regression).


## Feature Description

| Feature | Meaning |
|--------|---------|
CRIM | Per capita crime rate by town |
ZN | Proportion of residential land zoned for large lots |
INDUS | Proportion of non-retail business acres per town |
CHAS | Charles River dummy variable (1 if tract bounds river, 0 otherwise) |
NOX | Nitric oxide concentration (pollution level) |
RM | Average number of rooms per dwelling |
AGE | Proportion of owner-occupied units built before 1940 |
DIS | Distance to employment centres |
RAD | Index of accessibility to radial highways |
TAX | Property tax rate |
PTRATIO | Pupil–teacher ratio |
B | Proportion of Black population (legacy variable in dataset) |
LSTAT | Percentage of lower-income population |
MEDV | Median house price (target) in $1000s |

## Model Performance

| Model | Train R² | Test R² |
|-------|----------|---------|
Linear Regression | 0.751 | 0.669 |
Decision Tree | 1.000 | 0.858 |
Random Forest | 0.977 | ⭐ 0.892 |

**Best model: Random Forest**