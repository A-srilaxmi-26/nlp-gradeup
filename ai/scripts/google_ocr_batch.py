import os
from google.cloud import vision

# Initialize client
client = vision.ImageAnnotatorClient()

# INPUT folder (your images)
input_root = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\QP1\images"

# OUTPUT folder (text files)
output_root = r"C:\Users\ADDAGATLA SRI LAXMI\OneDrive\Desktop\miniproject\nlp-gradeup\ai\data\processed\QP1\ocr_text"

os.makedirs(output_root, exist_ok=True)

# Loop through each student folder
for student in os.listdir(input_root):

    student_path = os.path.join(input_root, student)

    if os.path.isdir(student_path):

        full_text = ""

        print(f"\n📄 Processing: {student}")

        # Loop through all pages
        for file in sorted(os.listdir(student_path)):

            if file.endswith(".png"):

                image_path = os.path.join(student_path, file)

                with open(image_path, "rb") as img:
                    content = img.read()

                image = vision.Image(content=content)

                response = client.text_detection(image=image)

                if response.text_annotations:
                    full_text += response.text_annotations[0].description + "\n"

        # Save output text
        output_file = os.path.join(output_root, f"{student}.txt")

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_text)

        print(f"✅ Saved: {student}.txt")

print("\n🎉 ALL OCR COMPLETED SUCCESSFULLY")