import joblib
import pandas as pd


def make_prediction(input_data):

    model = joblib.load("../models/model_pipeline.pkl")

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)

    return prediction[0]


if __name__ == "__main__":

    sample_input = {
        "OverallQual": 7,
        "GrLivArea": 1710,
        "TotalBsmtSF": 856,
        "GarageCars": 2,
        "YearBuilt": 2003,
        "YearRemodAdd": 2003,
        "FullBath": 2,
        "TotRmsAbvGrd": 8
    }

    predicted_price = make_prediction(sample_input)

    print("Predicted Price:", predicted_price)
