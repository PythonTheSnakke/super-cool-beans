import asyncio
import edge_tts

TEXT = "Why do cats purr? Scientists still debate the exact trick behind that cozy rumble."
VOICE = "en-US-AndrewMultilingualNeural"
OUTPUT_FILE = "voiceover.mp3"


async def main() -> None:
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save(OUTPUT_FILE)
    print(f"Saved {OUTPUT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
