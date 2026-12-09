# AI Placement Predictor

An AI-based student placement predictor and skill gap analyzer. Enter a student's academic, skill, and activity details, and the app estimates placement chances, benchmarks key skills, and suggests what to work on first.

<!-- Add a screenshot of the app here, for example: ![App screenshot](docs/screenshot.png) -->

## Features

- **Prediction form:** Enter academic, skill, and activity details to get a Placed / Not Placed result and a placement probability.
- **Career dashboard:** Compares the student's skills against benchmark targets and lists improvement priorities.
- **8-week roadmap:** Suggests a plan that focuses on the weakest areas.
- **Chat tab:** Describe a student in plain text, and the app extracts the details and runs the prediction. Details it doesn't recognize are filled with sample defaults, and the app flags them for review.

## Tech Stack

Python, Streamlit, pandas, NumPy, scikit-learn, joblib

## Project Structure

```
app/            Streamlit web app (app.py)
src/            Prediction code (predict.py) and tests (test_predict.py)
notebook/       Data exploration and placement analysis notebooks
models/         Saved trained model (placement_model.pkl)
data/           Student dataset (indian_engineering_placement_2026.csv)
reports/        Model comparison results
requirements.txt
```

## Model Results

Three feature sets were compared on the same test split:

| Model | Features | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---|---|---|---|---|---|
| Full Model | 22 | 0.805 | 0.840 | 0.866 | 0.853 | 0.881 |
| Without College Tier | 21 | 0.789 | 0.819 | 0.868 | 0.842 | 0.856 |
| Without College Tier and State | 20 | 0.789 | 0.820 | 0.866 | 0.842 | 0.857 |

The model was trained on synthetic data, so its probabilities should not be read as real-world placement odds. The skill benchmarks in the dashboard are hand-set targets, not values learned from data.

## Getting Started

**Requirements:** Python 3.11 (the dev container uses this version)

```bash
git clone https://github.com/skshanalam1508-debug/AI-Placement-Prediction.git
cd AI-Placement-Prediction
pip install -r requirements.txt
streamlit run app/app.py
```

The app opens at `http://localhost:8501`.

**Run the prediction test:**

```bash
python src/test_predict.py
```

**Use the dev container:** Open the repository in GitHub Codespaces or in VS Code with the Dev Containers extension. The app starts automatically on port 8501.

## Author

**Sk Shan Alam**, B.Tech student in Computer Science and Engineering (IoT, CS, BT stream)
GitHub: [@skshanalam1508-debug](https://github.com/skshanalam1508-debug)
