import shutil
import os
import tempfile
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from llm_image_connector import prompt_image_connector

app = FastAPI(title="ImageGPT")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/templates", StaticFiles(directory="templates"), name="templates")

@app.get("/", response_class=HTMLResponse)
async def root():
    return FileResponse("templates/index.html")

@app.post("/ask")
async def ask(prompt: str = Form(...), image: UploadFile = File(...)):
    if not prompt.strip():
        return JSONResponse({"error": "Prompt is required."}, status_code=400)

    tmp_path = None
    try:
        suffix = os.path.splitext(image.filename)[1] or ".png"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp_path = tmp.name
            shutil.copyfileobj(image.file, tmp)

        answer = prompt_image_connector(image_path=tmp_path, prompt_user=prompt)
        return {"answer": answer}

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)
