import os

# Read the topic from GitHub Actions, or use a default one
topic = os.environ.get("VIDEO_TOPIC", "Why do cats purr?")

# Open your prompt template file
with open("sector-explainer/prompts/explainer_prompt.txt", "r", encoding="utf-8") as f:
    template = f.read()

# Replace {{TOPIC}} with the actual topic
final_prompt = template.replace("{{TOPIC}}", topic)

print("=== READY TO SEND TO AI ===")
print(final_prompt)
