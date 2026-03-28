import os
import fitz

# FULL ABSOLUTE PATH (IMPORTANT)
pdf_path = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\raw\question paper\qp1.pdf"

output_folder = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\question_papers\QP1\images"

os.makedirs(output_folder, exist_ok=True)

# Check file exists
if not os.path.exists(pdf_path):
    print("❌ FILE NOT FOUND:", pdf_path)
    exit()

doc = fitz.open(pdf_path)

for i, page in enumerate(doc):
    pix = page.get_pixmap()
    pix.save(os.path.join(output_folder, f"page_{i}.png"))

print("✅ QP converted successfully")