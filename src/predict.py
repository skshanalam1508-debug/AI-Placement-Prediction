
import joblib
import pandas as pd
from pathlib import Path

# Find the saved model
PROJECT_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_DIR / "models" / "placement_model.pkl"

# Load the trained model
model = joblib.load(MODEL_PATH)


def predict_placement(student_data):
    # Convert student details into a DataFrame
    student = pd.DataFrame([student_data])

    # Predict placement
    prediction = model.predict(student)[0]
    probability = model.predict_proba(student)[0][1]

    # Display result
    status = "Placed" if prediction == 1 else "Not Placed"

    return {
        "prediction": status,
        "placement_probability": round(float(probability) * 100, 2)
    }
