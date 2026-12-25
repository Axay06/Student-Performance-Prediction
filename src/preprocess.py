import pandas as pd
from sklearn.model_selection import train_test_split

FEATURES = ["attendance", "study_hours",
            "previous_marks", "assignment_score"]
TARGET = "final_marks"

def load_data(path="data/students.csv"):
    df = pd.read_csv(path)
    return df.drop_duplicates().dropna()

def split_data(df):
    return train_test_split(
        df[FEATURES], df[TARGET],
        test_size=0.2, random_state=42
    )

if __name__ == "__main__":
    df = load_data()
    X_train, X_test, y_train, y_test = split_data(df)
    print("Train:", X_train.shape)
    print("Test:", X_test.shape)