from logic import run_analysis, JobPosting

if __name__ == "__main__":
    # Example input data
    posting = JobPosting(
        title="Python Developer",
        description="Looking for a developer with experience in Python, SQL, and Docker.",
        required_skills=["Python", "SQL", "Docker"]
    )
    
    result = run_analysis(posting)
    
    print("=== Job Analysis Results ===")
    print(f"Job Title: {result.title}")
    print(f"Matched Skills: {result.matched_skills}")
    print(f"Match Score: {result.match_score:.2f}%")