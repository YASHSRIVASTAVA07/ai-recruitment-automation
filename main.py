from src.matcher import score_candidate

sample_resume = """Python developer with experience in data analytics, SQL, automation, and APIs."""
sample_job = """Looking for a Python engineer with analytics, API integration, and automation skills."""

score = score_candidate(sample_resume, sample_job)
print(f"Candidate Match Score: {score:.2f}")
