import os
import json
from google import genai

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

prompt = """
Create an engaging 60-second cinematic
YouTube Short about a Bible story.

Requirements:
- Accurate Bible story and scripture references.
- Powerful opening hook.
- Approximately 130 words of narration.
- Six realistic cinematic visual prompts.
- Respectful biblical storytelling.
- Do not invent scripture quotations.
- Engaging YouTube title and description.
- Relevant hashtags.
- Vertical 9:16 visual composition.

Return a JSON object containing:
title, scripture, narration, scenes,
description, and hashtags.

Each scene must contain narration
and a detailed cinematic image prompt.
"""

response = client.models.generate_content(
    model=os.environ["GEMINI_MODEL"],
    contents=prompt,
    config={
        "response_mime_type": "application/json"
    }
)

script = json.loads(response.text)

with open("script.json", "w", encoding="utf-8") as file:
    json.dump(script, file, indent=2)

print("Bible video script generated successfully.")
