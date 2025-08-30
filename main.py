from fastapi import FastAPI, Form
from transformers import pipeline

app = FastAPI()

# Load HuggingFace models once at startup
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
qg_model = pipeline("text2text-generation", model="iarfmoose/t5-base-question-generator")

@app.get("/")
def root():
    return {"message": "StudyBuddy Backend Running 🚀"}

@app.post("/process_notes/")
async def process_notes(
    syllabus: str = Form(...),
    text: str = Form(...)
):
    """
    Input: syllabus type (e.g. 'GNDU CS Syllabus') + student notes (OCR scanned)
    Output: summary + generated questions
    """

    # Step 1: Summarization
    summary = summarizer(text, max_length=150, min_length=50, do_sample=False)[0]['summary_text']

    # Step 2: Question Generation (pass summarized text)
    raw_questions = qg_model(summary, max_length=64, num_return_sequences=5)
    questions = [q["generated_text"] for q in raw_questions]

    return {
        "syllabus": syllabus,
        "summary": summary,
        "questions": questions
    }
