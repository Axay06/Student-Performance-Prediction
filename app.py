import pandas as pd
import streamlit as st
from src.predict import predict_marks

st.set_page_config(page_title="Student Performance Predictor")
st.title("Student Performance Predictor")
st.write("Enter your details to estimate your final marks.")
cols = ["attendance", "study_hours",
        "previous_marks", "assignment_score"]

with st.form("details"):
    left, right = st.columns(2)
    a = left.number_input("Attendance (%)", 0.0, 100.0, value=None)
    h = right.number_input("Study hours per day", 0.0, 16.0, value=None)
    p = left.number_input("Previous marks", 0.0, 100.0, value=None)
    s = right.number_input("Assignment score", 0.0, 100.0, value=None)
    if st.form_submit_button("Predict my score", type="primary"):
        if None in (a, h, p, s):
            st.session_state.pop("data", None)
            st.error("Please fill in all four fields.")
        else:
            st.session_state.data = (a, h, p, s)

if "data" in st.session_state:
    a, h, p, s = st.session_state.data
    marks = predict_marks(a, h, p, s)
    st.metric("Predicted final marks", f"{marks:.1f} / 100")
    st.progress(int(marks))
    if a < 40 or not 1 <= h <= 8 or not 35 <= p <= 95 or s < 40:
        st.info("Some values are outside the training range, "
                "so this estimate is less reliable.")
    if marks < 40:
        st.error("At risk")
    elif marks < 60:
        st.warning("Average")
    else:
        st.success("Doing well")

    st.subheader("You vs the sample class")
    avg = pd.read_csv("data/students.csv")[cols].mean()
    you = pd.Series([a, h, p, s], index=cols)
    st.bar_chart(pd.DataFrame({"You": you, "Average": avg}),
                 stack=False)
    st.download_button("Download my report",
                       f"Predicted marks: {marks:.1f}/100",
                       "report.txt")

st.caption("Demo trained on synthetic data. "
           "Not a real academic assessment.")