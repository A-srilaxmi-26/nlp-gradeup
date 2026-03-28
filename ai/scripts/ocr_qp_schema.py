from google.cloud import vision
import os

# Initialize client
client = vision.ImageAnnotatorClient()


def ocr_folder(input_folder, output_file):
    full_text = ""

    if not os.path.exists(input_folder):
        print("❌ Folder not found:", input_folder)
        return

    for file in sorted(os.listdir(input_folder)):

        if file.endswith(".png"):

            path = os.path.join(input_folder, file)

            try:
                with open(path, "rb") as f:
                    content = f.read()

                image = vision.Image(content=content)
                response = client.text_detection(image=image)

                if response.text_annotations:
                    full_text += response.text_annotations[0].description + "\n"

                print("✅ Processed:", file)

            except Exception as e:
                print(f"❌ Error in {file}: {e}")

    # Save output
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(full_text)

    print(f"🎉 Saved OCR text → {output_file}")


# =========================
# QUESTION PAPER OCR
# =========================

ocr_folder(
    input_folder=r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\question_papers\QP1\images",
    output_file=r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\question_papers\QP1\text\qp.txt"
)


# =========================
# SCHEMA OCR
# =========================

ocr_folder(
    input_folder=r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\schema\schema1\images",
    output_file=r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\schema\schema1\text\schema.txt"
)