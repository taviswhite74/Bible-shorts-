import os
import json
import time
import requests
from pathlib import Path
from urllib.parse import quote

api_key = os.environ.get(
    "POLLINATIONS_API_KEY", ""
).strip()

if not api_key.startswith("sk_"):
    raise ValueError(
        "Missing or invalid Pollinations secret key."
    )

with open("script.json", "r", encoding="utf-8") as f:
    script = json.load(f)

scenes = (
    script.get("visual_prompts")
    or script.get("image_prompts")
    or script.get("scenes")
)

if not isinstance(scenes, list) or not scenes:
    raise ValueError("No visual prompts found.")

folder = Path("images")
folder.mkdir(exist_ok=True)

headers = {
    "Authorization": f"Bearer {api_key}",
    "User-Agent": "BibleShorts/1.0"
}

for i, scene in enumerate(scenes[:6], 1):

    if isinstance(scene, dict):
        scene = (
            scene.get("visual_prompt")
            or scene.get("image_prompt")
            or scene.get("prompt")
            or scene.get("description")
            or json.dumps(scene)
        )

    prompt = (
        f"{scene}. "
        "Photorealistic cinematic Bible scene, "
        "historically authentic ancient clothing, "
        "dramatic lighting, realistic faces, "
        "epic atmosphere, detailed environment, "
        "vertical 9:16 composition, "
        "no text, no watermark."
    )

    url = (
        "https://gen.pollinations.ai/image/"
        + quote(prompt, safe="")
    )

    params = {
        "model": "black-forest-labs/flux.1-schnell",
        "width": 576,
        "height": 1024,
        "seed": int(time.time()) + i
    }

    print(f"Generating scene {i}...", flush=True)

    for attempt in range(3):

        try:
            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=180
            )

            if response.status_code == 401:
                raise SystemExit(
                    "ERROR: Invalid Pollinations API key."
                )

            if response.status_code == 402:
                raise SystemExit(
                    "ERROR: Insufficient Pollinations credits."
                )

            if response.status_code == 403:
                raise SystemExit(
                    "ERROR: Check API key permissions."
                )

            response.raise_for_status()

            if not response.headers.get(
                "Content-Type", ""
            ).startswith("image/"):
                raise RuntimeError("Invalid image response.")

            extension = (
                ".png"
                if response.content.startswith(b"\x89PNG")
                else ".jpg"
            )

            output = folder / f"scene_{i:02d}{extension}"
            output.write_bytes(response.content)

            print(f"SUCCESS: Saved {output}")
            break

        except (requests.RequestException, RuntimeError) as e:
            print(f"Attempt {attempt + 1} failed.")

            if attempt == 2:
                raise

            time.sleep(30)

    time.sleep(10)

print("SUCCESS: All cinematic images generated.")
