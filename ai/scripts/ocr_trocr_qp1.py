import cv2
import os
from PIL import Image
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

# ===== LOAD MODEL =====
processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-handwritten")

# ===== PATHS =====
input_folder = "../data/processed/QP1/images"
output_folder = "../data/processed/QP1/ocr_text"

os.makedirs(output_folder, exist_ok=True)


# ===== LINE EXTRACTION FUNCTION =====
def extract_lines(image_path):
    img = cv2.imread(image_path, 0)

    # 🔥 Remove noise
    img = cv2.GaussianBlur(img, (5, 5), 0)

    # 🔥 Binary threshold
    _, thresh = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY_INV)

    # 🔥 Detect text lines
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (80, 5))
    dilated = cv2.dilate(thresh, kernel, iterations=1)

    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    lines = []
    for c in contours:
        x, y, w, h = cv2.boundingRect(c)

        # 🔥 Filter small noise
        if h > 25 and w > 100:
            line = img[y:y + h, x:x + w]

            # 🔥 Improve resolution
            line = cv2.resize(line, None, fx=2, fy=2)

            lines.append((y, line))

    # 🔥 Sort top to bottom
    lines = sorted(lines, key=lambda x: x[0])

    return [l[1] for l in lines]


# ===== MAIN LOOP =====
for roll in os.listdir(input_folder):

    student_path = os.path.join(input_folder, roll)
    full_text = ""

    for img_file in sorted(os.listdir(student_path)):

        img_path = os.path.join(student_path, img_file)

        print(f"📄 Processing {roll} → {img_file}")

        lines = extract_lines(img_path)

        for line_img in lines:

            pil_img = Image.fromarray(line_img).convert("RGB")

            pixel_values = processor(images=pil_img, return_tensors="pt").pixel_values

            ids = model.generate(pixel_values, max_length=128)

            text = processor.batch_decode(ids, skip_special_tokens=True)[0]

            full_text += text + "\n"

        full_text += "\n"

    # ===== SAVE OUTPUT =====
    with open(os.path.join(output_folder, f"{roll}.txt"), "w", encoding="utf-8") as f:
        f.write(full_text)

    print(f"✅ Completed: {roll}")


print("\n🎉 ALL OCR DONE SUCCESSFULLY!")