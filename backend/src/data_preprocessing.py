# src/data_preprocessing.py

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def load_data(path):
    """
    Load dataset from given path
    """
    df = pd.read_csv(path)
    return df


def preprocess_data(df):
    """
    Perform data cleaning and preprocessing
    Returns processed feature matrix X and target y
    """
    
    # Handle missing values
    df.fillna(df.median(numeric_only=True), inplace=True)

    # Separate features and target
    X = df.drop("SalePrice", axis=1)
    y = df["SalePrice"]

    # One-hot encode categorical variables
    X = pd.get_dummies(X, drop_first=True)

    # Feature scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler

