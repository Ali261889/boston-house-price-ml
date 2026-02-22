"""
eda.py
Basic Exploratory Data Analysis (EDA) for the Boston house price dataset.
Creates a few key plots and prints correlations with the target (MEDV).
"""

import pandas as pd
import matplotlib.pyplot as plt

def main() -> None:
    df = pd.read_csv("data/boston.csv")

    print("Shape (rows, cols):", df.shape)
    print("\nColumns:\n", df.columns.tolist())

    print("\nInfo:")
    df.info()

    print("\nMissing values per column:")
    print(df.isna().sum().sort_values(ascending=False))

    print("\nTarget (MEDV) summary:")
    print(df["MEDV"].describe())

    print("\nCorrelation with MEDV (sorted):")
    corr = df.corr(numeric_only=True)["MEDV"].sort_values(ascending=False)
    print(corr)

    # ---- Plots ----
    plt.hist(df["MEDV"], bins=30)
    plt.title("Distribution of House Prices (MEDV)")
    plt.xlabel("Price (MEDV, in $1000s)")
    plt.ylabel("Count")
    plt.show()

    plt.scatter(df["RM"], df["MEDV"])
    plt.title("Rooms (RM) vs Price (MEDV)")
    plt.xlabel("Average number of rooms (RM)")
    plt.ylabel("Price (MEDV, in $1000s)")
    plt.show()

    plt.scatter(df["LSTAT"], df["MEDV"])
    plt.title("LSTAT vs Price (MEDV)")
    plt.xlabel("Lower status population % (LSTAT)")
    plt.ylabel("Price (MEDV, in $1000s)")
    plt.show()

if __name__ == "__main__":
    main()