import json
from fastapi import FastAPI, Form, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import Request
import asyncio

from ai_service import analyze_syllabus
from pdf_service import extract_text_from_pdf
from youtube_service import search_youtube_playlist
from image_service import extract_text_from_image


app = FastAPI()

# Increase the default upload limits by configuring the multipart parser
from starlette.formparsers import MultiPartParser

# Set maximum file size to 50MB for multipart forms
MultiPartParser.max_file_size = 50 * 1024 * 1024

# -------------------------------
# CORS (OK for now)
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # fine for now, can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# STATIC FILES (FRONTEND)
# -------------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")


# -------------------------------
# FRONTEND ENTRY POINT
# -------------------------------
@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")


# -------------------------------
# HELPER: ATTACH YT PLAYLISTS
# -------------------------------
def attach_playlists(data: dict):
    for unit in data.get("units", []):
        for level in ["very_important", "important"]:
            new_list = []

            for topic in unit.get(level, []):
                query = f"{topic} full course playlist"
                playlist = search_youtube_playlist(query)

                new_list.append({
                    "topic": topic,
                    "playlist": playlist
                })

            unit[level] = new_list

    return data


# -------------------------------
# ANALYZE TEXT
# -------------------------------
@app.post("/analyze-text")
async def analyze_text(
    text: str = Form(...),
    include_playlists: bool = Form(True)
):
    try:
        if not text or not text.strip():
            return {"error": "No text provided", "subject": "Empty Input", "units": []}
            
        raw = analyze_syllabus(text)
        if not raw or not raw.strip():
            return {"error": "AI service returned empty response", "subject": "Processing Error", "units": []}
            
        data = json.loads(raw)

        if include_playlists:
            data = attach_playlists(data)

        return data
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        return {"error": "Failed to process AI response", "subject": "Processing Error", "units": []}
    except Exception as e:
        print(f"Text Analysis Error: {e}")
        return {"error": f"An error occurred: {str(e)}", "subject": "Processing Error", "units": []}


# -------------------------------
# ANALYZE PDF
# -------------------------------
@app.post("/analyze-pdf")
async def analyze_pdf(
    pdf: UploadFile = File(...),
    include_playlists: bool = Form(True)
):
    try:
        text = extract_text_from_pdf(pdf.file)
        if not text or not text.strip():
            return {"error": "No text could be extracted from the PDF", "subject": "Empty PDF", "units": []}
            
        raw = analyze_syllabus(text)
        if not raw or not raw.strip():
            return {"error": "AI service returned empty response", "subject": "Processing Error", "units": []}
            
        data = json.loads(raw)

        if include_playlists:
            data = attach_playlists(data)

        return data
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        return {"error": "Failed to process AI response", "subject": "Processing Error", "units": []}
    except Exception as e:
        print(f"PDF Analysis Error: {e}")
        return {"error": f"An error occurred: {str(e)}", "subject": "Processing Error", "units": []}


# -------------------------------
# ANALYZE IMAGE
# -------------------------------
@app.post("/analyze-image")
async def analyze_image(
    image: UploadFile = File(...),
    include_playlists: bool = Form(True)
):
    try:
        text = extract_text_from_image(image.file)
        if not text or not text.strip():
            return {"error": "No text could be extracted from the image", "subject": "Empty Image", "units": []}
            
        raw = analyze_syllabus(text)
        if not raw or not raw.strip():
            return {"error": "AI service returned empty response", "subject": "Processing Error", "units": []}
            
        data = json.loads(raw)

        if include_playlists:
            data = attach_playlists(data)

        return data
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        return {"error": "Failed to process AI response", "subject": "Processing Error", "units": []}
    except Exception as e:
        print(f"Image Analysis Error: {e}")
        return {"error": f"An error occurred: {str(e)}", "subject": "Processing Error", "units": []}
