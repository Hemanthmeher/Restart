import os
import uuid
import shutil
import traceback
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from services.aggregator import Aggregator
from services.content_evaluator import ContentEvaluator

load_dotenv()

app = FastAPI(title="InterviewIQ Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------
# GENERATE QUESTION ENDPOINT
# ---------------------------
@app.post("/generate-question")
async def generate_question(role: str = Form(...), type: str = Form(...)):
    try:
        ce = ContentEvaluator()
        question = ce.generate_question(role, type)

        # Clean accidental quotes from LLM
        question = question.strip().strip('"')

        return {"question": question}

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ---------------------------
# EVALUATE ANSWER ENDPOINT
# ---------------------------
@app.post("/evaluate-answer")
async def evaluate_answer(
    audio: UploadFile = File(...),
    question: str = Form(...),
    role: str = Form(...)
):
    temp_dir = "temp_audio"
    os.makedirs(temp_dir, exist_ok=True)

    # Preserve original extension safely
    original_extension = os.path.splitext(audio.filename)[1]
    if not original_extension:
        original_extension = ".wav"

    file_path = os.path.join(temp_dir, f"{uuid.uuid4()}{original_extension}")

    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)

        # Process evaluation
        aggregator = Aggregator()
        report = await aggregator.process(file_path, question, role)

        return report

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


# ---------------------------
# ROOT HEALTH CHECK
# ---------------------------
@app.get("/")
def health():
    return {"status": "InterviewIQ Backend Running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)