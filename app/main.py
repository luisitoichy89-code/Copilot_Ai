from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import zipfile
import os

app = FastAPI(
    title="Copilot Ultra Pro Max",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
OUTPUT_ZIP = "project.zip"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def root():
    return {"status": "Copilot activo 🚀", "docs": "/docs"}


@app.post("/chat")
def chat(data: dict):
    prompt = data.get("prompt", "")

    return {
        "response": f"🧠 Copilot: recibí -> {prompt}"
    }


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    return {"status": "archivo recibido", "file": file.filename}


@app.get("/build")
def build():
    with zipfile.ZipFile(OUTPUT_ZIP, "w") as zipf:
        for root_dir, _, files in os.walk(UPLOAD_DIR):
            for file in files:
                zipf.write(os.path.join(root_dir, file), arcname=file)

    return FileResponse(OUTPUT_ZIP, filename="copilot.zip")
