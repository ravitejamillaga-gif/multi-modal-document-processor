import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.schemas import DocumentInformation


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def extract_information_from_image(file_path: str) -> DocumentInformation:

    prompt = """
You are a document information extraction system.

Analyze the uploaded image and extract all useful information from the document.

Return ONLY valid JSON.

Do NOT use Markdown.
Do NOT use ```json.
Do NOT use ```.

The JSON must contain:

name
email
phone
location
skills
education
experience
projects

education must be a JSON array.

Each education object must contain:

degree
institution
year

experience must be a JSON array.

Each experience object must contain:

company
role
duration
description

projects must be a JSON array.

Each project object must contain:

name
role
technologies
description

If information is not available, use an empty string.

If a list has no information, return an empty list.
"""

    with open(file_path, "rb") as image_file:

        image_bytes = image_file.read()

    extension = file_path.lower()

    if extension.endswith(".png"):
        mime_type = "image/png"
    else:
        mime_type = "image/jpeg"


    image = types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            prompt,
            image
        ]
    )

    response_text = response.text.strip()

    if response_text.startswith("```json"):
        response_text = response_text[7:]

    elif response_text.startswith("```"):
        response_text = response_text[3:]

    if response_text.endswith("```"):
        response_text = response_text[:-3]

    response_text = response_text.strip()

    import json

    data = json.loads(response_text)

    information = DocumentInformation.model_validate(data)

    return information