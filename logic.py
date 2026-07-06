import string
from typing import List
from models import JobPosting, JobAnalysisResult

def extract_keywords(description: str) -> List[str]:
    # Split the description and strip any surrounding punctuation from each word
    words = description.lower().split()
    return [word.strip(string.punctuation) for word in words]

def match_skills(keywords: List[str], required_skills: List[str]) -> List[str]:
    return [s for s in required_skills if s.lower() in keywords]

def calculate_score(matched_skills: List[str], required_skills: List[str]) -> float:
    if not required_skills:
        return 0.0
    return len(matched_skills) / len(required_skills) * 100.0

def run_analysis(posting: JobPosting) -> JobAnalysisResult:
    keywords = extract_keywords(posting.description)
    matched = match_skills(keywords, posting.required_skills)
    score = calculate_score(matched, posting.required_skills)
    return JobAnalysisResult(
        title=posting.title,
        matched_skills=matched,
        match_score=score
    )
