import os
import fitz

# FULL PATH (IMPORTANT)
pdf_path = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\raw\schema\schema1.pdf"

output_folder = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\schema\schema1\images"

os.makedirs(output_folder, exist_ok=True)

# Check file exists
if not os.path.exists(pdf_path):
    print("❌ Schema file not found:", pdf_path)
    exit()

try:
    doc = fitz.open(pdf_path)

    for i, page in enumerate(doc):
        pix = page.get_pixmap()
        pix.save(os.path.join(output_folder, f"page_{i}.png"))

    print("✅ Schema converted successfully!")

except Exception as e:
    print(f"❌ Error: {e}")