import os
import json
from google import genai

# Secure API configuration
api_key = os.getenv("GEMINI_API_KEY", "").strip()
model = os.getenv("GEMINI_MODEL", "").strip()

if not api_key:
    raise SystemExit("ERROR: Missing Gemini API key.")

if any(char.isspace() for char in api_key):
    raise SystemExit("ERROR: API key contains invalid whitespace.")

if not api_key.isascii():
    raise SystemExit("ERROR: API key contains invalid characters.")

if not model:
    raise SystemExit("ERROR: Missing Gemini model.")

client = genai.Client(api_key=api_key)

# Bible Shorts content instructions
prompt = """
You are a professional cinematic Bible storyteller.

Create one engaging 60-second YouTube Short
based on an accurate biblical story.

REQUIREMENTS:

1. Select a Bible story.
2. Include accurate scripture references.
3. Start with a powerful three-second hook.
4. Write approximately 130 words of narration.
5. Divide the story into six cinematic scenes.
6. Create detailed realistic image prompts.
7. Use historically appropriate environments.
8. Use dramatic lighting and realistic characters.
9. Design visuals for vertical 9:16 video.
10. End with a meaningful biblical message.
11. Generate an engaging YouTube title.
12. Generate a description and relevant hashtags.
13. Never fabricate scripture quotations.

Return only valid JSON using this structure:

{
  "title": "Video title",
  "scripture": "Bible reference",
  "narration": "Complete narration",
  "scenes": [
    {
      "scene": 1,
      "narration": "Scene narration",
      "image_prompt": "Detailed cinematic visual"
    }
  ],
  "description": "YouTube description",
  "hashtags": ["#Bible", "#Jesus", "#Shorts"]
}

Include exactly six scenes.
"""

# Generate content
try:
    print("Connecting to Gemini AI...")

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    script = json.loads(response.text)

    required = [
        "title",
        "scripture",
        "narration",
        "scenes",
        "description",
        "hashtags"
    ]

    for field in required:
        if field not in script:
            raise ValueError("Missing field: " + field)

    if len(script["scenes"]) != 6:
        raise ValueError("Expected six scenes.")

    with open("script.json", "w", encoding="utf-8") as file:
        json.dump(
            script,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("SUCCESS: Bible script generated.")
    print("Title:", script["title"])
    print("Scripture:", script["scripture"])
    print("Output saved to script.json")

except Exception as error:
    message = str(error).replace(api_key, "[REDACTED]")
    print("ERROR:", type(error).__name__)
    print(message)
    raise SystemExit(1) from None
