import cv2
import pytesseract
from pathlib import Path

# Configure Tesseract (Windows users must give full path, e.g., r"C:\Program Files\Tesseract-OCR\tesseract.exe")
pytesseract.pytesseract.tesseract_cmd = r"tesseract"

class OCRProcessor:
    def __init__(self, image_dir="syllabus_images", output_dir="extracted_texts"):
        self.image_dir = Path(image_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def preprocess_image(self, img_path):
        """Enhance image for better OCR results"""
        img = cv2.imread(str(img_path))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        return thresh

    def extract_text(self, img_path):
        """Extract text from a single image"""
        processed_img = self.preprocess_image(img_path)
        text = pytesseract.image_to_string(processed_img, lang="eng")
        return text

    def process_all_images(self):
        """Extract text from all syllabus images"""
        extracted_data = {}
        for img_file in self.image_dir.glob("*.jpg"):  # change to *.png if needed
            text = self.extract_text(img_file)
            output_file = self.output_dir / f"{img_file.stem}.txt"
            output_file.write_text(text, encoding="utf-8")
            extracted_data[img_file.stem] = text
        return extracted_data


if __name__ == "__main__":
    ocr = OCRProcessor()
    data = ocr.process_all_images()
    print("✅ OCR Extraction Completed. Extracted files saved in 'extracted_texts/' folder.")
