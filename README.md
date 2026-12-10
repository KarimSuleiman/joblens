# Project 1: JobLens

**Status:** not started. Begins after `00-learning-sprint/` is done.

**What:** a tool that reads a job ad (German or English) and returns validated JSON: title, company, location, employment type, required / nice-to-have skills, language requirements, years of experience, summary. Anything the ad doesn't state is `null`; the tool never guesses.

**Why it's first:** it covers the core of AI Engineering in a small, finishable scope: structured output, validation, testing without the network, and above all **evaluation**.

## Changes vs. the original PLAN.md (in Downloads)
The detailed plan gets rewritten here when the project starts. Already decided:
- Use the API's native structured output + Pydantic validation, not "strip code fences and parse".
- No `temperature` setting (current models reject it).
- Don't hand-write retry/backoff blindly: the SDK already retries; learn what it covers.
- Evaluation with a **dev set** (for tuning prompts) and a separate **test set** (reported once), so v1 → v2 results aren't overfitting.
- A **keyword baseline** and a **cheap vs. bigger model** comparison, so the numbers mean something.
- Deploy the API to a cloud service at the end.
- Mixed working agreement (I write the core; Claude writes plumbing and explains it).
