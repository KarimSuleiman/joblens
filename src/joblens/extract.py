from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

from joblens.models import JobPosting

load_dotenv()
client = Anthropic()


def extract_job(ad_text: str) -> JobPosting:
    prompt = f"""Extract the job details from the ad below.

Rules:
-if the ad doesnt mention anyrhing about the company, location, german level or salary, return null for those fields
-if the german language is not in the criteria i made it will fill there 
-the german_text and salary_text should return exactly as in the ad the ai dont change anything in it 
- Put a skill in nice_to_have_skills if the ad uses words like "von Vorteil", "wünschenswert", "idealerweise", "kein Muss", "nice to have" or "a plus". Put all other skills the ad asks for in required_skills. If a skill is given as an example, keep the full meaning: write "Cloud-Plattform wie AWS", not just "AWS".
Job ad:
{ad_text}"""

    response = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
        output_format=JobPosting,
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"Claude stopped early: {response.stop_reason}")

    job = response.parsed_output
    if job is None:
        raise RuntimeError("Claude returned no job data")
    return job


if __name__ == "__main__":
    ad_text = Path("ads/example_01.txt").read_text(encoding="utf-8")
    job = extract_job(ad_text)
    print(job.model_dump_json(indent=2))