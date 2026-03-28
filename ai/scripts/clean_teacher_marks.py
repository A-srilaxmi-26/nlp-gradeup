import pandas as pd
import os

input_file = "ai/data/processed/teacher_marks/Report.xlsx"
output_file = "ai/data/processed/teacher_marks/clean_marks.xlsx"

# =========================
# AUTO FIND HEADER ROW
# =========================

df_temp = pd.read_excel(input_file, engine="openpyxl", header=None)

header_row = None

for i in range(len(df_temp)):
    row = df_temp.iloc[i].astype(str).str.lower()

    if any("roll" in cell for cell in row):
        header_row = i
        break

if header_row is None:
    raise Exception("❌ Could not find header row")

print("✅ Header found at row:", header_row)

# =========================
# LOAD AGAIN WITH CORRECT HEADER
# =========================

df = pd.read_excel(input_file, engine="openpyxl", header=header_row)

df.columns = [str(col).strip() for col in df.columns]

print("📊 Final Columns:", df.columns)

# =========================
# FIND ROLL COLUMN
# =========================

roll_col = None

for col in df.columns:
    if "roll" in col.lower():
        roll_col = col

if roll_col is None:
    raise Exception("❌ Roll column still not found")

print("✅ Roll column:", roll_col)

# =========================
# PROCESS DATA
# =========================

rows = []

for _, row in df.iterrows():

    roll = str(row[roll_col]).strip()

    # ---- Q1 (A–J) ----
    sub_parts = list("ABCDEFGHIJ")

    for part in sub_parts:
        if part in df.columns:

            val = row[part]

            if pd.notna(val):
                rows.append({
                    "Roll": roll,
                    "Q.No": "1" + part.lower(),
                    "Teacher Marks": float(val)
                })

    # ---- Q2–Q7 ----
    for col in df.columns:

        if str(col).startswith("Q"):

            val = row[col]

            if pd.notna(val):

                q_no = col.replace("Q", "").strip()

                rows.append({
                    "Roll": roll,
                    "Q.No": q_no,
                    "Teacher Marks": float(val)
                })

# =========================
# SAVE CLEAN FILE
# =========================

clean_df = pd.DataFrame(rows)

os.makedirs(os.path.dirname(output_file), exist_ok=True)
clean_df.to_excel(output_file, index=False)

print("\n🎉 CLEAN FILE READY")
print("Saved at:", output_file)