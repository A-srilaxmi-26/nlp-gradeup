import os
import json
import pandas as pd

# =========================
# PATHS (MATCH YOUR PROJECT)
# =========================

answers_folder = "ai/data/processed/answer sheets/structured_text"
qp_file = "ai/data/processed/question_papers/QP1/text/clean_qp.txt"
schema_file = "ai/data/processed/schema/schema_auto.json"
teacher_file = "ai/data/processed/teacher_marks/Report.xlsx"

output_file = "ai/rubric_data/all_students_combined.xlsx"
os.makedirs("ai/rubric_data", exist_ok=True)


# =========================
# LOAD QUESTIONS
# =========================

questions = {}

with open(qp_file, "r", encoding="utf-8") as f:
    for line in f:
        if "|" in line:
            q, text = line.split("|", 1)
            questions[q.strip()] = text.strip()

print("✅ Questions loaded:", len(questions))


# =========================
# LOAD SCHEMA
# =========================

with open(schema_file, "r", encoding="utf-8") as f:
    schema = json.load(f)

print("✅ Schema loaded:", len(schema))


# =========================
# LOAD TEACHER MARKS
# =========================

teacher_df = pd.read_excel(teacher_file)

# normalize column names (VERY IMPORTANT)
teacher_df.columns = [col.strip() for col in teacher_df.columns]

# expected columns → adjust if needed
# Roll | Q.No | Manual Marks

teacher_df["Roll"] = teacher_df["Roll"].astype(str)
teacher_df["Q.No"] = teacher_df["Q.No"].astype(str)

print("✅ Teacher marks loaded")


# =========================
# PROCESS STUDENTS
# =========================

rows = []

for file in os.listdir(answers_folder):

    if file.endswith(".txt"):

        roll = file.replace(".txt", "")
        print("📄 Processing:", roll)

        answers = {}

        # read student answers
        with open(os.path.join(answers_folder, file), "r", encoding="utf-8") as f:
            for line in f:
                if "|" in line:
                    q, ans = line.split("|", 1)
                    answers[q.strip()] = ans.strip()

        # match all questions
        for q in questions:

            question_text = questions.get(q, "")
            student_ans = answers.get(q, "")

            schema_q = schema.get(q, {})
            schema_keywords = ", ".join(schema_q.get("keywords", []))

            # get teacher marks
            teacher_row = teacher_df[
                (teacher_df["Roll"] == roll) &
                (teacher_df["Q.No"] == q)
            ]

            teacher_marks = (
                teacher_row["Manual Marks"].values[0]
                if not teacher_row.empty else ""
            )

            rows.append({
                "Roll": roll,
                "Q.No": q,
                "Question": question_text,
                "Schema Keywords": schema_keywords,
                "Student Answer": student_ans,
                "Teacher Marks": teacher_marks
            })


# =========================
# SAVE FINAL EXCEL
# =========================

df = pd.DataFrame(rows)

df.to_excel(output_file, index=False)

print("\n🎉 FINAL DATASET CREATED SUCCESSFULLY")
print("📁 Saved at:", output_file)