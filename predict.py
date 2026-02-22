
import joblib
import pandas as pd

def main() -> None:
    model = joblib.load("best_model.pkl")
    print("Model loaded: best_model.pkl")

    columns = [
        "CRIM","ZN","INDUS","CHAS","NOX","RM","AGE","DIS",
        "RAD","TAX","PTRATIO","B","LSTAT"
    ]

    example_house = pd.DataFrame([[
        0.1, 0.0, 7.0, 0.0, 0.5, 6.0,
        60.0, 4.0, 4.0, 300.0, 18.0, 390.0, 10.0
    ]], columns=columns)

    pred = model.predict(example_house)[0]

    print("\nPrediction:")
    print("Predicted MEDV (in $1000s):", pred)
    print("Approx price ($):", pred * 1000)

if __name__ == "__main__":
    main()