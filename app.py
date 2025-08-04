from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from utils import summarize_text
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Text Summarizer!"}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".txt"):
        return JSONResponse(content={"error": "Only .txt files are supported."}, status_code=400)

    content = await file.read()
    text = content.decode("utf-8")

    try:
        summary = summarize_text(text)
    except Exception as e:
        return JSONResponse(content={"error": f"Summarization failed: {str(e)}"}, status_code=500)

    return {"filename": file.filename, "summary": summary}
