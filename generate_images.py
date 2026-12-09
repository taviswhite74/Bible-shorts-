
import os
import json
from pathlib import Path
from urllib.request import urlretrieve

import fal_client

if not os.getenv("FAL_KEY", "").strip():
    raise ValueError("Missing FAL_KEY GitHub secret.")

with open("script.json", "r", encoding="utf-8") as f:
    script = json.load(f)

scenes = (
    script.get("visual_prompts")
    or script.get("image_prompts")
    or script.get("scenes")
    or script.get("visuals")
)

if not isinstance(scenes, list) or len(scenes) < 6:
    raise ValueError("Expected six visual prompts in script.json.")

Path("images").mkdir(exist_ok=True)

for i, scene in enumerate(scenes[:6], start=1):

    if isinstance(scene, dict):
        scene = (
            scene.get("visual_prompt")
            or scene.get("image_prompt")
            or scene.get("prompt")
            or scene.get("description")
            or scene.get("visual")
        )

    if not isinstance(scene, str) or not scene.strip():
        raise ValueError(f"Invalid prompt for scene {i}")

    prompt = (
        scene + ", photorealistic biblical cinema, "
        "historically accurate ancient clothing, "
        "dramatic cinematic lighting, "
        "realistic human anatomy, "
        "highly detailed environments, "
        "epic atmosphere, vertical composition, "
        "no text, no watermark, no modern objects"
    )

    print(f"Generating scene {i}...", flush=True)

    result = fal_client.subscribe(
        "fal-ai/flux-2/flash",
        arguments={
            "prompt": prompt,
            "image_size": {
                "width": 768,
                "height": 1360
            },
            "num_images": 1,
            "output_format": "jpeg",
            "enable_safety_checker": True
        }
    )

    image_url = result["images"][0]["url"]
    filename = f"images/scene_{i}.jpg"

    urlretrieve(image_url, filename)

    print(f"SUCCESS: {filename}", flush=True)

print("SUCCESS: All six cinematic images generated.")
