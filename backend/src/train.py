import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error


def train_and_evaluate(data_path):

    df = pd.read_csv(data_path)

    # 🎯 Selected Important Features
    selected_features = [
        "OverallQual",
        "GrLivArea",
        "TotalBsmtSF",
        "GarageCars",
        "YearBuilt",
        "YearRemodAdd",
        "FullBath",
        "TotRmsAbvGrd"
    ]

    X = df[selected_features]
    y = df["SalePrice"]

    # Numerical preprocessing
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    # Full model pipeline
    model_pipeline = Pipeline([
        ("preprocessor", numeric_pipeline),
        ("model", LinearRegression())
    ])

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train
    model_pipeline.fit(X_train, y_train)

    # Evaluate
    y_pred = model_pipeline.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    print("RMSE:", rmse)

    # Save model
    joblib.dump(model_pipeline, "../models/model_pipeline.pkl")
    print("Model saved successfully.")


if __name__ == "__main__":
    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_PATH = os.path.join(BASE_DIR, "..", "data", "train.csv")

    train_and_evaluate(DATA_PATH)
