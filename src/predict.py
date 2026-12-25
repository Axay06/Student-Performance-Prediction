from pathlib import Path
import joblib
import pandas as pd

path = Path(__file__).parent.parent / "models" / "model.pkl"
model = joblib.load(path)

def predict_marks(attendance, study_hours,
                  previous_marks, assignment_score):
    row = pd.DataFrame([{
        "attendance": attendance,
        "study_hours": study_hours,
        "previous_marks": previous_marks,
        "assignment_score": assignment_score,
    }])
    return float(min(max(model.predict(row)[0], 0), 100))