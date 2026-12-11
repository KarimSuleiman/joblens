from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()
ad_text = Path("ads/example_01.txt").read_text(encoding="utf-8")
prompt = (
    f"what is the the role, the skills, the German level and the salary.:\n\n{ad_text}"
)
response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": prompt},
    ],
)
if response.stop_reason != "end_turn":
    raise RuntimeError(f"Claude stopped early: {response.stop_reason}")
for block in response.content:
    if block.type == "text":
        print(block.text)
print(response.stop_reason)
print(response.usage)
cost_calculation = (
    response.usage.input_tokens * 0.10 / 1_000_000
    + response.usage.output_tokens * 0.50 / 1_000_000
)
print(f"Estimated cost: ${cost_calculation:.6f}")
