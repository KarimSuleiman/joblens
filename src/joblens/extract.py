from pathlib import Path

from anthropic import Anthropic, transform_schema
from dotenv import load_dotenv

from joblens.models import JobPosting

load_dotenv()
client = Anthropic()


def extract_job(ad_text: str) -> JobPosting:
    prompt = f"""Extract the job details from the ad below.

Rules:
-if the ad doesnt mention anyrhing about the company, location, german level or salary, return null for those fields
- Set german_level only if the ad names an exact level, such as B2 or C1. If the ad only describes it, such as "fließend" or "sehr gute Deutschkenntnisse", use null. Do not convert the words into a level.
-the german_text and salary_text should return exactly as in the ad the ai dont change anything in it 
- Put a skill in nice_to_have_skills if the ad uses words like "von Vorteil", "wünschenswert", "idealerweise", "kein Muss", "nice to have" or "a plus". Put all other skills the ad asks for in required_skills. If a skill is given as an example, keep the full meaning: write "Cloud-Plattform wie AWS", not just "AWS".
- Write each skill as a short name without words that describe the level: write "Python", not "Gute Kenntnisse in Python", and "REST APIs", not "Erste Erfahrungen mit REST-APIs". Do not put languages such as German or English in the skill lists.
- For location, return only the city, without the street or any remote or on-site details.
- Keep skills in the same language as the ad. Do not translate them.
- If the ad accepts one of several skills, such as "PyTorch or TensorFlow", keep them together as one item. Do not split them.
- Copy the title exactly as written in the ad. Do not shorten it.
- Set company only if the ad gives the company's actual name. If it only describes the company, use null.

Job ad:
{ad_text}"""

    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}],
        output_config={
            "format": {"type": "json_schema", "schema": transform_schema(JobPosting)}
        },
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"Claude stopped early: {response.stop_reason}")

    for block in response.content:
        if block.type == "text":
            return JobPosting.model_validate_json(block.text)
    raise RuntimeError("Claude returned no job data")


if __name__ == "__main__":
    for path in sorted(Path("ads").glob("*.txt")):
        print(f"\n=== {path.name} ===")
        job = extract_job(path.read_text(encoding="utf-8"))
        print(job.model_dump_json(indent=2))