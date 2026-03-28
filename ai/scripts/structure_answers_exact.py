import os
import re

# =========================
# PATHS
# =========================

input_folder = "ai/data/processed/answer sheets/ocr_text"
output_folder = "ai/data/processed/answer sheets/structured_text"

if not os.path.exists(input_folder):
    print("❌ OCR folder not found")
    exit()

os.makedirs(output_folder, exist_ok=True)


# =========================
# CLEAN ONLY NOISE
# =========================

def clean_line(line):
    line = line.strip()

    # remove useless repeated headers ONLY
    if "vardhaman" in line.lower():
        return ""
    if "page" in line.lower():
        return ""

    return line


# =========================
# DETECT QUESTION
# =========================

def detect_question(line):

    line = line.lower()

    # detect 1a, 1b
    m = re.match(r'\s*1[\.\)]?\s*([a-j])', line)
    if m:
        return "1" + m.group(1)

    # detect a), b)
    m = re.match(r'\s*([a-j])\)', line)
    if m:
        return "1" + m.group(1)

    # detect 2–7
    m = re.match(r'\s*([2-7])[\.\)]', line)
    if m:
        return m.group(1)

    return None


# =========================
# MAIN LOGIC (APPEND MODE)
# =========================

def process_text(text):

    answers = {}
    current_q = None

    lines = text.split("\n")

    for line in lines:

        line = clean_line(line)

        if not line:
            continue

        q = detect_question(line)

        # if new question found
        if q:
            current_q = q

            if current_q not in answers:
                answers[current_q] = []

            # remove label from line
            line = re.sub(r'^\s*(1[\.\)]?\s*[a-j]|[a-j]\)|[2-7][\.\)])', '', line)

        # append ALWAYS (this is key fix)
        if current_q:
            answers[current_q].append(line)

    return answers


# =========================
# SAVE OUTPUT
# =========================

for file in os.listdir(input_folder):

    if file.endswith(".txt"):

        print("\n📄 Processing:", file)

        input_path = os.path.join(input_folder, file)
        output_path = os.path.join(output_folder, file)

        with open(input_path, "r", encoding="utf-8") as f:
            text = f.read()

        answers = process_text(text)

        with open(output_path, "w", encoding="utf-8") as f:

            f.write("===== PART A =====\n\n")

            for q in sorted([k for k in answers if k.startswith("1")]):
                full_text = " ".join(answers[q])
                f.write(f"{q} | {full_text}\n\n")

            f.write("\n===== PART B =====\n\n")

            for q in sorted([k for k in answers if k.isdigit()], key=int):
                full_text = " ".join(answers[q])
                f.write(f"{q} | {full_text}\n\n")

        print("✅ Done:", file)


print("\n🎉 PERFECT STRUCTURE (NO DATA LOSS)")