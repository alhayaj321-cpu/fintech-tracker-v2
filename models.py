from dataclasses import dataclass
from typing import List

@dataclass
class JobPosting:
    title: str
    description: str
    required_skills: List[str]

@dataclass
class JobAnalysisResult:
    title: str
    matched_skills: List[str]
    match_score: float
