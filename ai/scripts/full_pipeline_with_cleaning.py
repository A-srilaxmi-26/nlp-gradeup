import re
import os
import pandas as pd

# ======================
# PATH
# ======================
input_file = "ai/data/processed/teacher_marks/ocr_text.txt"
output_file = "ai/data/processed/teacher_marks/final_output.csv"

# ======================
# READ TEXT
# ======================
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

# ======================
# FIX TEXT
# ======================
text = text.replace(",", ".")
text = re.sub(r'\s+', ' ', text)

# ======================
# ROLL PATTERN (FIXED)
# ======================
roll_pattern = r'2\d{4}[A-Z]\d{4}'
matches = list(re.finditer(roll_pattern, text))

rows = []

for i in range(len(matches)):
    start = matches[i].start()
    end = matches[i+1].start() if i+1 < len(matches) else len(text)

    chunk = text[start:end]
    roll = matches[i].group()

    nums = re.findall(r'\d+\.\d+|\d+', chunk)
    nums = [n for n in nums if n != roll]

    # FIX OCR ERRORS
    cleaned = []
    for n in nums:
        if n == "1000":
            cleaned.append("10")
        elif n == "00":
            cleaned.append("0")
        else:
            cleaned.append(n)

    if len(cleaned) < 17:
        continue

    cleaned = cleaned[:17]

    row = [roll] + cleaned
    rows.append(row)

# ======================
# CREATE DATAFRAME
# ======================
columns = ["Roll","1a","1b","1c","1d","1e","1f","1g","1h","1i","1j","Q2","Q3","Q4","Q5","Q6","Q7","Total"]

df = pd.DataFrame(rows, columns=columns)

# ======================
# SAVE
# ======================
df.to_csv(output_file, index=False)

print("🔥 FULL DATASET READY")
print("Saved at:", output_file)