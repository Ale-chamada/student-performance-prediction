import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression
from pathlib import Path

# Load dataset
project_root = Path(__file__).resolve().parent.parent
data_path = project_root / "data" / "student_data.csv"
data = pd.read_csv(data_path)

# Prepare data
X = data[[
    "study_hours",
    "attendance",
    "previous_marks",
    "sleep_hours",
    "assignments_completed"
]]
y = data["pass"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# UI
st.title("🎓 Student Performance Prediction")

st.write("Enter student details:")

study_hours = st.slider("Study Hours", 0.0, 12.0, 5.0)
attendance = st.slider("Attendance (%)", 0.0, 100.0, 75.0)
marks = st.slider("Previous Marks", 0.0, 100.0, 60.0)
sleep = st.slider("Sleep Hours", 0.0, 10.0, 7.0)
assignment = st.slider("Assignments Completed", 0, 20, 5)

# Prediction
if st.button("Predict"):
    new_student = [[study_hours, attendance, marks, sleep, assignment]]
    prediction = model.predict(new_student)

    if prediction[0] == 1:
        st.success("✅ Student will PASS")
    else:
        st.error("❌ Student will FAIL")