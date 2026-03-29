"""
Generate a synthetic student dataset for the Student Performance Prediction project.

Run from project root:
    python src/generate_sample_data.py

Requires: pandas (see requirements.txt)

Uses Python's ``random`` module with a fixed seed so the CSV is reproducible
and matches the sample file included in ``data/student_data.csv``.
"""

import random
from pathlib import Path

import pandas as pd

random.seed(42)
N_STUDENTS = 350


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    out_path = project_root / "data" / "student_data.csv"

    records = []
    for student_id in range(1, N_STUDENTS + 1):
        study_hours = round(random.uniform(0.5, 12.0), 2)
        attendance = round(random.uniform(55.0, 100.0), 2)
        previous_marks = round(random.uniform(30.0, 100.0), 2)
        sleep_hours = round(random.uniform(4.0, 10.0), 2)
        assignments_completed = random.randint(0, 20)

        # Synthetic rule: study, attendance, marks, and assignments drive passing;
        # moderate sleep (about 6–9 hours) adds a small bonus.
        sleep_bonus = 5.0 if (6.0 <= sleep_hours <= 9.0) else 0.0
        raw_score = (
            study_hours * 4.0
            + attendance * 0.35
            + previous_marks * 0.25
            + assignments_completed * 3.0
            + sleep_bonus
        )
        # Threshold chosen so pass/fail are reasonably balanced for learning (~40–60% pass).
        noise = random.gauss(0.0, 12.0)
        pass_label = 1 if (raw_score + noise) > 118.0 else 0

        records.append(
            {
                "student_id": student_id,
                "study_hours": study_hours,
                "attendance": attendance,
                "previous_marks": previous_marks,
                "sleep_hours": sleep_hours,
                "assignments_completed": assignments_completed,
                "pass": pass_label,
            }
        )

    df = pd.DataFrame(records)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()
