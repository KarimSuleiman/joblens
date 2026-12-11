from typing import Literal

from pydantic import BaseModel


class JobPosting(BaseModel):
    title: str
    company: str | None = None
    location: str | None = None
    required_skills: list[str]
    nice_to_have_skills: list[str]
    german_level: Literal["A1", "A2", "B1", "B2", "C1", "C2"] | None = None
    german_text: str | None = None
    salary_text: str | None = None
