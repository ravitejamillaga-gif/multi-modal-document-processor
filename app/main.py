import os

from fastapi import FastAPI, UploadFile, File, HTTPException

from app.services.pdf_service import extract_text_from_pdf
from app.services.llm_service import extract_information
from app.services.image_service import extract_information_from_image


app = FastAPI(
    title="Multi-Modal Document Processor API",
    description="AI-powered API for extracting structured information from PDF and image documents.",
    version="1.0.0"
)


UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Multi-Modal Document Processor API is running"
    }


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        text = extract_text_from_pdf(file_path)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the PDF."
            )

        information = extract_information(text)

        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "PDF uploaded and processed successfully",
            "extracted_information": information
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )


@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):

    allowed_types = [
        "image/png",
        "image/jpeg",
        "image/jpg"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only PNG and JPEG images are supported."
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        information = extract_information_from_image(file_path)

        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "Image uploaded and processed successfully",
            "extracted_information": information
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )