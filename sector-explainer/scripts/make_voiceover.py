import os
import soundfile as sf
from kokoro import KPipeline

TEXT = (
    "Why do cats purr? Scientists still debate the exact trick behind that cozy"
    " rumble."
)
VOICE = "af_heart"
OUTPUT_FILE = "voiceover.wav"

print("Starting Kokoro pipeline...")
pipeline = KPipeline(lang_code="a")
generator = pipeline(TEXT, voice=VOICE)

wrote_audio = False
for i, (gs, ps, audio) in enumerate(generator):
  if audio is not None and len(audio) > 0:
    sf.write(OUTPUT_FILE, audio, 24000, format="WAV")
    wrote_audio = True
    print(f"Wrote {OUTPUT_FILE} from chunk {i}")
    break

if not wrote_audio or not os.path.exists(OUTPUT_FILE):
  raise RuntimeError(f"Failed to create {OUTPUT_FILE}")

print("File size (bytes):", os.path.getsize(OUTPUT_FILE))
