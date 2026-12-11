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
- Set german_level only if the ad names an exact level, such as B2 or C1. If the ad only describes it, such as "fließend" or "sehr gute Deutschkenntnisse", use null. Do not convert the words into a level.
-the german_text and salary_text should return exactly as in the ad the ai dont change anything in it 
-skills are required to have that are in the required section and the nice to have skills are the ones that are in the nice to have section of the ad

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