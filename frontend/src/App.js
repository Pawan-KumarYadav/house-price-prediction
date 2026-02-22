import React, { useState } from "react";
import "./App.css";

function App() {
  const [formData, setFormData] = useState({
    OverallQual: "",
    GrLivArea: "",
    TotalBsmtSF: "",
    GarageCars: "",
    YearBuilt: "",
    YearRemodAdd: "",
    FullBath: "",
    TotRmsAbvGrd: ""
  });

  const [prediction, setPrediction] = useState(null);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: Number(e.target.value)
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const response = await fetch("http://127.0.1:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(formData)
    });

    const data = await response.json();
    setPrediction(data.predicted_price);
  };

  return (
    <div className="container">
      <h1>House Price Prediction</h1>

      <form onSubmit={handleSubmit}>
        {Object.keys(formData).map((key) => (
          <input
            key={key}
            type="number"
            name={key}
            placeholder={key}
            onChange={handleChange}
            required
          />
        ))}

        <button type="submit">Predict</button>
      </form>

      {prediction && (
        <h2>Predicted Price: ₹ {prediction.toFixed(2)}</h2>
      )}
    </div>
  );
}

export default App;
