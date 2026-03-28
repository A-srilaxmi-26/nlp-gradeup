import os
import fitz  # PyMuPDF

input_folder = "../data/raw/answer_sheets/QP2"
output_folder = "../data/processed/QP2/images"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):

    if file.endswith(".pdf"):

        roll = file.replace(".pdf", "")

        student_folder = os.path.join(output_folder, roll)
        os.makedirs(student_folder, exist_ok=True)

        pdf_path = os.path.join(input_folder, file)

        doc = fitz.open(pdf_path)

        for i, page in enumerate(doc):
            pix = page.get_pixmap()
            pix.save(os.path.join(student_folder, f"page_{i}.png"))

        print("Converted:", roll)

print("All PDFs converted successfully!")