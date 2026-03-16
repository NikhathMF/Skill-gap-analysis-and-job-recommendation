import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(_file_))))

from utils.job_scraper import JobScraper

def test_adzuna():
    scraper = JobScraper()
    
    # Test with sample skills
    sample_skills = [
        {'skill': 'python', 'category': 'Programming', 'confidence': 0.9},
        {'skill': 'java', 'category': 'Programming', 'confidence': 0.8}
    ]
    
    jobs = scraper.get_job_recommendations(sample_skills)
    
    print(f"Found {len(jobs)} jobs")
    for job in jobs[:3]:  # Show first 3 jobs
        print(f"📌 {job['title']} at {job['company']}")
        print(f"   Source: {job['source']}")
        print(f"   Match: {job['match_percentage']}%")
        print(f"   Skills: {', '.join(job['skills_required'])}")
        print("---")

if _name_ == "_main_":
    test_adzuna()