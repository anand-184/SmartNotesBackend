import json
from pathlib import Path

class SyllabusProcessor:
    def __init__(self, input_dir="extracted_texts", output_file="syllabus.json"):
        self.input_dir = Path(input_dir)
        self.output_file = Path(output_file)

    def clean_text(self, text):
        """Basic cleaning: remove extra spaces, line breaks"""
        text = text.replace("\n", " ").replace("\t", " ")
        text = " ".join(text.split())  # remove multiple spaces
        return text

    def structure_syllabus(self, raw_text):
        """
        Convert syllabus text into structured format.
        Example:
        - Subject
        - Units
        - Topics
        """
        structured = {}
        lines = raw_text.split(". ")
        subject = lines[0] if lines else "Unknown Subject"
        structured["subject"] = subject
        structured["units"] = []

        unit = {}
        for line in lines[1:]:
            if "Unit" in line or "UNIT" in line:
                if unit:
                    structured["units"].append(unit)
                unit = {"title": line.strip(), "topics": []}
            else:
                if unit:
                    unit["topics"].append(line.strip())

        if unit:
            structured["units"].append(unit)

        return structured

    def process_all_files(self):
        """Process all extracted text files into structured syllabus"""
        final_data = {}
        for text_file in self.input_dir.glob("*.txt"):
            raw_text = text_file.read_text(encoding="utf-8")
            cleaned = self.clean_text(raw_text)
            structured = self.structure_syllabus(cleaned)
            final_data[text_file.stem] = structured

        # Save JSON
        self.output_file.write_text(json.dumps(final_data, indent=4), encoding="utf-8")
        return final_data


if __name__ == "__main__":
    syllabus = SyllabusProcessor()
    data = syllabus.process_all_files()
    print("✅ Syllabus JSON Created → syllabus.json")
