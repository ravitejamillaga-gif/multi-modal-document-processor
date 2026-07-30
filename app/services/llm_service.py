import os
import json

from dotenv import load_dotenv
from google import genai

from app.schemas import DocumentInformation


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key=api_key)


def extract_information(text: str) -> DocumentInformation:

    prompt = f"""
You are a document information extraction system.

Extract information from the document.

Return ONLY valid JSON.

Do NOT use Markdown.
Do NOT use ```json.
Do NOT use ```.

The JSON must contain these fields:

name
email
phone
location
skills
education
experience
projects

IMPORTANT:

skills must contain the person's skills.

education must be a JSON array of objects.

Each education object must contain:

degree
institution
year

experience must be a JSON array of objects.

Each experience object must contain:

company
role
duration
description

projects must be a JSON array of objects.

Each project object must contain:

name
role
technologies
description

technologies should preferably be a JSON array of strings.

For example:

"technologies": [
    "Python",
    "SQL",
    "Pandas"
]

If a field is not available, use an empty string.

If a list has no information, return an empty list.

Document:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    response_text = response.text.strip()

    if response_text.startswith("```json"):
        response_text = response_text[7:]

    elif response_text.startswith("```"):
        response_text = response_text[3:]

    if response_text.endswith("```"):
        response_text = response_text[:-3]

    response_text = response_text.strip()

    data = json.loads(response_text)

    information = DocumentInformation.model_validate(data)

    return information