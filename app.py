import base64
from pathlib import Path
import streamlit as st
from src.predict import predict_marks

st.set_page_config(page_title="Student Performance Predictor")
st.title("Student Performance Predictor")
kind = st.radio("Choose a section", horizontal=True,
    options=["School", "College", "Competitive exam", "ML Prediction"])

names = {"School": "school", "College": "college",
         "Competitive exam": "exam", "ML Prediction": "ml"}
path = Path(__file__).parent / "images" / f"{names[kind]}.jpg"
if path.exists():
    img = base64.b64encode(path.read_bytes()).decode()
    st.markdown(f"""<style>
    .stApp {{background: linear-gradient(rgba(10,12,20,.65),
      rgba(10,12,20,.65)),
      url("data:image/jpeg;base64,{img}") center/cover fixed;}}
    [data-testid="stHeader"] {{background: transparent;}}
    </style>""", unsafe_allow_html=True)

def score(label):
    return st.number_input(label, 0, 100, 60)

if kind == "School":
    board = st.radio("Board", ["CBSE", "ICSE / ISC"], horizontal=True)
    level = st.selectbox("Class", [9, 10, 11, 12])
    if level <= 10:
        subjects = ["English", "Hindi", "Maths", "Physics", "Chemistry",
                    "Biology", "History/Civics", "Geography"]
        if board != "CBSE":
            subjects[1] = "Second Language"
            subjects.append("Computer Applications")
    else:
        stream = st.selectbox("Stream", ["PCM", "PCB", "Commerce"])
        subjects = ["English"] + {
            "PCM": ["Physics", "Chemistry", "Maths"],
            "PCB": ["Physics", "Chemistry", "Biology"],
            "Commerce": ["Accounts",
                "Business Studies" if board == "CBSE" else "Commerce",
                "Economics"],
        }[stream]
    att = score("Attendance (%)")
    marks = {x: score(f"{x} (%)") for x in subjects}
    st.metric("Current average", f"{sum(marks.values())/len(marks):.1f}%")
    if att < 75:
        st.warning("Attendance is below 75%.")
    st.subheader("How to improve")
    tip = ("read NCERT well and solve CBSE sample papers."
           if board == "CBSE" else
           "study your textbook and solve CISCE specimen papers.")
    for x in sorted(marks, key=marks.get)[:3]:
        st.write(f"**{x}**: {tip}")
elif kind == "College":
    courses = {"B.Tech": "coding and core subjects",
        "BCA": "programming and DBMS", "MCA": "projects and DSA",
        "BBA": "case studies", "MBA": "presentations",
        "B.Com": "accounting", "B.Sc": "practicals",
        "BA": "answer writing", "B.Pharm": "pharmacology"}
    course = st.selectbox("Course", list(courses))
    focus = courses[course]
    if course == "B.Tech":
        branches = {"CSE": "coding and DSA", "IT": "coding and networks",
            "AI/ML": "maths and ML", "ECE": "circuits and signals",
            "EE": "power and machines", "ME": "thermodynamics",
            "Civil": "structures"}
        focus = branches[st.selectbox("Branch", list(branches))]
    att = score("Attendance (%)")
    internal = score("Internal marks (%)")
    assign = score("Assignment score (%)")
    sgpa = st.number_input("Last SGPA", 0.0, 10.0, 7.0)
    st.metric("Estimated semester score",
              f"{0.4*internal + 0.2*assign + 4*sgpa:.0f}%")
    if att < 75:
        st.warning("Attendance is below 75%.")
    st.subheader("How to improve")
    st.write(f"- Practise {focus} 3 to 4 times a week.")
    st.write("- Revise lectures within a day and submit work early.")
    st.write("- Solve previous semester papers.")

elif kind == "Competitive exam":
    exams = {"NEET UG": (720, -180, 4), "JEE Main": (300, -75, 4),
             "CUET UG (one subject)": (250, -50, 5),
             "GATE": (100, -33, 2)}
    exam = st.selectbox("Exam", list(exams))
    top, low, per = exams[exam]
    now = st.number_input("Latest mock score", low, top, 0, key=exam)
    goal = st.number_input("Target score", 0, top, int(top*0.7),
                           key=exam + "goal")
    st.metric("Mock level", f"{now} / {top}")
    gap = goal - now
    if gap > 0:
        st.info(f"You need {gap} more marks, about "
                f"{-(-gap//per)} more correct answers.")
    else:
        st.success("Target reached.")
    st.subheader("How to improve")
    st.write("- Solve previous year papers with a timer.")
    st.write("- Keep a mistake notebook and revise it weekly.")
    st.write("- Avoid pure guesses because of negative marking.")

else:
    a = st.number_input("Attendance (%)", 0.0, 100.0, 75.0, key="ml_a")
    h = st.number_input("Study hours per day", 0.0, 16.0, 4.0)
    p = st.number_input("Previous marks", 0.0, 100.0, 60.0)
    s = st.number_input("Assignment score", 0.0, 100.0, 70.0)
    m = predict_marks(a, h, p, s)
    st.metric("Predicted final marks", f"{m:.1f} / 100")
    st.subheader("How to improve")
    st.write("- Attend regularly and study in focused blocks.")
    st.write("- Finish assignments on time and learn from feedback.")
    st.caption("Model trained on synthetic data... Demo only.")