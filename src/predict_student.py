import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
data_path = project_root / "data" / "student_data.csv"

data = pd.read_csv(data_path)

# Features and target
X = data[[
    "study_hours",
    "attendance",
    "previous_marks",
    "sleep_hours",
    "assignments_completed"
]]

y = data["pass"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

print("Model trained successfully!")

# User input
study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance: "))
marks = float(input("Enter previous marks: "))
sleep = float(input("Enter sleep hours: "))
assignment = float(input("Enter assignments completed: "))

new_student = [[study_hours, attendance, marks, sleep, assignment]]

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("Student will PASS")
else:
    print("Student will FAIL")