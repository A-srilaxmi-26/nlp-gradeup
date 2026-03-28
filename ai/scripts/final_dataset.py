import os
import json
import pandas as pd

# =========================
# ABSOLUTE PATH FIX
# =========================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

TEACHER_FILE = os.path.join(DATA_DIR, "teacher_marks", "FINAL_CLEAN.txt")

# ⚠️ IMPORTANT: space in folder name
ANSWERS_DIR = os.path.join(DATA_DIR, "answer sheets", "structured_text")

QUESTIONS_FILE = os.path.join(DATA_DIR, "question_papers", "QP1", "text", "clean_qp.txt")
SCHEMA_FILE = os.path.join(DATA_DIR, "schema", "schema_auto.json")

OUTPUT_DIR = os.path.join(BASE_DIR, "data", "final", "student_excels")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# QUESTION ORDER
# =========================
QUESTIONS_ORDER = [
    "1a","1b","1c","1d","1e","1f","1g","1h","1i","1j",
    "2","3","4","5","6","7"
]

# =========================
# LOAD QUESTIONS
# =========================
def load_questions():
    qmap = {}

    if not os.path.exists(QUESTIONS_FILE):
        print("❌ Questions file missing")
        return qmap

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if "|" in line:
                try:
                    q, text = line.split("|", 1)
                    qmap[q.strip()] = text.strip()
                except:
                    continue

    return qmap

# =========================
# LOAD SCHEMA
# =========================
def load_schema():
    if not os.path.exists(SCHEMA_FILE):
        print("❌ Schema file missing")
        return {}

    with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# =========================
# LOAD TEACHER MARKS
# =========================
def load_teacher_marks():
    data = {}

    if not os.path.exists(TEACHER_FILE):
        print("❌ Teacher file missing")
        return data

    with open(TEACHER_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line or line.startswith("Roll"):
                continue

            parts = line.split(",")

            if len(parts) < 18:
                continue

            roll = parts[0]
            marks = parts[1:17]

            data[roll] = marks

    return data

# =========================
# EXTRACT ANSWERS
# =========================
def extract_answers(text):
    answers = {}

    for line in text.split("\n"):
        if "|" in line:
            try:
                q, ans = line.split("|", 1)
                q = q.strip().replace(")", "").replace(".", "")
                answers[q] = ans.strip()
            except:
                continue

    return answers

# =========================
# BUILD ANSWER MAP
# =========================
def build_answer_map():
    amap = {}

    if not os.path.exists(ANSWERS_DIR):
        print("❌ Answers folder not found:", ANSWERS_DIR)
        return amap

    for f in os.listdir(ANSWERS_DIR):
        if f.endswith(".txt"):
            key = f.replace(".txt", "")
            amap[key] = f

    return amap

# =========================
# MAIN FUNCTION
# =========================
def build_student_excels():

    print("🔄 Loading data...")

    question_map = load_questions()
    schema_data = load_schema()
    teacher_data = load_teacher_marks()
    answer_map = build_answer_map()

    print(f"✅ Questions: {len(question_map)}")
    print(f"✅ Schema: {len(schema_data)}")
    print(f"✅ Students: {len(teacher_data)}")

    created = 0

    for roll, marks in teacher_data.items():

        # 🔥 SMART MATCHING
        matched_file = None

        for key in answer_map:
            if roll in key or key in roll:
                matched_file = answer_map[key]
                break

        if not matched_file:
            print(f"⚠ Missing answers for {roll}")
            continue

        file_path = os.path.join(ANSWERS_DIR, matched_file)

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        extracted = extract_answers(text)

        rows = []

        for i, q in enumerate(QUESTIONS_ORDER):

            schema_info = schema_data.get(q, {})

            rows.append({
                "Roll": roll,
                "Question_ID": q,
                "Question_Text": question_map.get(q, ""),
                "Student_Answer": extracted.get(q, ""),
                "Keywords": ", ".join(schema_info.get("keywords", [])),
                "Max_Marks": schema_info.get("marks", 0),
                "Teacher_Marks": float(marks[i])
            })

        df = pd.DataFrame(rows)

        output_path = os.path.join(OUTPUT_DIR, f"{roll}.xlsx")
        df.to_excel(output_path, index=False)

        created += 1

    print("\n🔥 STUDENT EXCELS CREATED SUCCESSFULLY")
    print(f"📁 Output Folder: {OUTPUT_DIR}")
    print(f"📊 Students Processed: {created}")


# =========================
# RUN
# =========================
if __name__ == "__main__":
    build_student_excels()