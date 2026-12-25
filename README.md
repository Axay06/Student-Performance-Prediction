# AI-Driven Student Performance Prediction System

Predicts a student's final marks from attendance, study hours,
previous marks and assignment score, and flags at-risk students.

## Tech stack
Python, pandas, scikit-learn, Streamlit

## Run locally
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src/generate_data.py
python src/train.py
streamlit run app.py
```

## Results (test set)
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| Linear Regression | 3.58 | 4.54 | 0.846 |
| Random Forest | 4.13 | 5.19 | 0.799 |

## Note
The data is synthetic (500 records generated from a formula),
so these results do not reflect real students.