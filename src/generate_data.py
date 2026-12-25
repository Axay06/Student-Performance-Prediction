import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 500

df = pd.DataFrame({
    "attendance": rng.uniform(40, 100, n),
    "study_hours": rng.uniform(1, 8, n),
    "previous_marks": rng.uniform(35, 95, n),
    "assignment_score": rng.uniform(40, 100, n),
})

df["final_marks"] = (
    0.2 * df["attendance"]
    + 2.5 * df["study_hours"]
    + 0.4 * df["previous_marks"]
    + 0.2 * df["assignment_score"]
    + rng.normal(0, 4, n)
).clip(0, 100)

df.round(1).to_csv("data/students.csv", index=False)
print(df.head())