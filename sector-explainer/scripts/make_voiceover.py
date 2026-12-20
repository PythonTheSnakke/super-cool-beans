import soundfile as sf
from kokoro import KPipeline

TEXT = "Why do cats purr? Scientists still debate the exact trick behind that cozy rumble."
VOICE = "am_lewis"  # US female; try "am_michael" (US male) or "bm_george" (UK male)
OUTPUT_FILE = "voiceover.wav"

# 'a' = American English, 'b' = British English
pipeline = KPipeline(lang_code="a")
generator = pipeline(TEXT, voice=VOICE)

for i, (gs, ps, audio) in enumerate(generator):
    sf.write(OUTPUT_FILE, audio, 24000)
    print(f"Saved {OUTPUT_FILE}")
    break
