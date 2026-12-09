import asyncio
import json
import edge_tts

async def main():
    with open("script.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    narration = data.get("narration") or data.get("script")

    if not isinstance(narration, str) or not narration.strip():
        raise ValueError("Narration text not found in script.json")

    print("Generating cinematic narration...")

    voice = edge_tts.Communicate(
        text=narration,
        voice="en-US-GuyNeural",
        rate="-5%",
        pitch="-8Hz"
    )

    await voice.save("narration.mp3")

    print("SUCCESS: Voice narration generated.")
    print("Output saved to narration.mp3")

asyncio.run(main())
