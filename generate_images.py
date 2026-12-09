import json
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote, urlencode

with open("script.json", "r", encoding="utf-8") as f:
    script = json.load(f)

scenes = (
    script.get("visual_prompts")
    or script.get("image_prompts")
    or script.get("scenes")
)

if not isinstance(scenes, list) or not scenes:
    raise ValueError("No visual prompts found in script.json")

folder = Path("images")
folder.mkdir(exist_ok=True)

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
        "Photorealistic cinematic biblical scene, "
        "historically authentic ancient clothing, "
        "dramatic lighting, realistic faces, "
        "epic atmosphere, detailed environment, "
        "vertical 9:16 composition, "
        "no text, no watermark."
    )

    params = urlencode({
        "width": 576,
        "height": 1024,
        "model": "black-forest-labs/flux.1-schnell",
        "seed": int(time.time()) + i
    })

    url = (
        "https://gen.pollinations.ai/image/"
        + quote(prompt, safe="")
        + "?" + params
    )

    print(f"Generating scene {i}...")

    request = Request(
        url,
        headers={"User-Agent": "BibleShorts/1.0"}
    )

    with urlopen(request, timeout=180) as response:
        data = response.read()

        if not response.headers.get(
            "Content-Type", ""
        ).startswith("image/"):
            raise RuntimeError("Invalid image response")

    extension = ".png" if data.startswith(
        b"\x89PNG"
    ) else ".jpg"

    output = folder / f"scene_{i:02d}{extension}"
    output.write_bytes(data)

    print(f"Saved: {output}")
    time.sleep(15)

print("SUCCESS: Cinematic images generated.")
