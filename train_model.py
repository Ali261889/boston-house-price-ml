import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
import joblib
 


# Load data
df = pd.read_csv("data/boston.csv")

X = df.drop("MEDV", axis=1)
y = df["MEDV"]

# Train / Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(random_state=42)
}

# Train & Evaluate
results = []

for name, model in models.items():
    model.fit(X_train, y_train)

    train_r2 = model.score(X_train, y_train)
    test_r2 = model.score(X_test, y_test)

    results.append((name, train_r2, test_r2))

# Show results
print("\nModel Performance Comparison:\n")
for name, train_r2, test_r2 in results:
    print(f"{name}")
    print(f"   Train R²: {train_r2:.3f}")
    print(f"   Test  R²: {test_r2:.3f}")
    print("-" * 30)

   

best_model = models["Random Forest"]

importances = best_model.feature_importances_
features = X.columns

plt.figure(figsize=(10,5))
plt.barh(features, importances)
plt.title("Feature Importance - Random Forest")
plt.show()

# Save model
joblib.dump(best_model, "best_model.pkl")
print("✅ Best model saved as best_model.pkl")