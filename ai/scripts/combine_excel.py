import os
import pandas as pd

# ======================
# PATHS (ABSOLUTE SAFE)
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FOLDER = os.path.join(BASE_DIR, "data", "final", "student_excels")
OUTPUT_FILE = os.path.join(BASE_DIR, "data", "final", "final_dataset.csv")

# ======================
# CHECK FOLDER
# ======================
if not os.path.exists(INPUT_FOLDER):
    print("❌ Folder not found:", INPUT_FOLDER)
    exit()

all_data = []
files_processed = 0

# ======================
# READ ALL EXCEL FILES
# ======================
for file in os.listdir(INPUT_FOLDER):

    if file.endswith(".xlsx"):

        path = os.path.join(INPUT_FOLDER, file)

        try:
            df = pd.read_excel(path)

            # remove empty rows if any
            df = df.dropna(how="all")

            all_data.append(df)
            files_processed += 1

        except Exception as e:
            print(f"⚠ Error reading {file}: {e}")

# ======================
# COMBINE
# ======================
if len(all_data) == 0:
    print("❌ No data found")
    exit()

final_df = pd.concat(all_data, ignore_index=True)

# ======================
# SAVE
# ======================
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

final_df.to_csv(OUTPUT_FILE, index=False)

print("\n🔥 COMBINE SUCCESSFUL")
print(f"📁 Saved at: {OUTPUT_FILE}")
print(f"📊 Files processed: {files_processed}")
print(f"📊 Total rows: {len(final_df)}")