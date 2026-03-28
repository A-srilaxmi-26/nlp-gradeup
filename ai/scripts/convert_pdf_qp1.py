import os
import fitz  # PyMuPDF

# QP1 paths (relative to ai/scripts)
input_folder = "../data/raw/answer_sheets/QP1"
output_folder = "../data/processed/QP1/images"

os.makedirs(output_folder, exist_ok=True)

# Check if folder exists (prevents crash)
if not os.path.exists(input_folder):
    print("❌ Input folder not found:", input_folder)
    exit()

for file in os.listdir(input_folder):

    if file.lower().endswith(".pdf"):

        roll = file.replace(".pdf", "")

        student_folder = os.path.join(output_folder, roll)
        os.makedirs(student_folder, exist_ok=True)

        pdf_path = os.path.join(input_folder, file)

        try:
            doc = fitz.open(pdf_path)

            for i, page in enumerate(doc):
                pix = page.get_pixmap()
                pix.save(os.path.join(student_folder, f"page_{i}.png"))

            print("✅ Converted:", roll)

        except Exception as e:
            print(f"❌ Error processing {file}: {e}")

print("🎉 All QP1 PDFs converted successfully!")