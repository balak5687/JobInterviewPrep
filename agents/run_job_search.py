#!/usr/bin/env python3
"""
Run Job Search - Fetch real job listings from job boards
"""

from job_search_agent import job_search_agent, search_jobs_manual
from strands import Session

def main():
    print("🔍 Starting Automated Job Search...\n")

    # Get search URLs for Dublin
    searches = search_jobs_manual("Senior Software Engineer", "Dublin")

    # Create a session to maintain context
    session = Session(agent=job_search_agent, session_id="job-search-session-1")

    print("📊 Searching Indeed Ireland for Senior Engineering roles...\n")

    # Use the agent to search Indeed Ireland
    indeed_ireland = searches[0]  # First one is Indeed.ie

    prompt = f"""
    I need you to search for senior engineering jobs with visa sponsorship in Ireland.

    Please fetch this URL: {indeed_ireland['url']}

    Then:
    1. Extract all job listings from the page
    2. For each job, identify:
       - Company name
       - Job title
       - Location
       - Whether visa sponsorship is mentioned
       - Job URL/ID
    3. Focus ONLY on truly senior-level roles (15+ years experience indicators)
    4. Look for visa sponsorship keywords
    5. Save the promising ones using the save_job tool

    Extract at least 5-10 senior roles that mention visa sponsorship or relocation.
    """

    print("Agent is fetching and analyzing job listings...")
    print("This may take 30-60 seconds...\n")

    result = session.send(prompt)

    print("\n" + "="*80)
    print("RESULTS:")
    print("="*80)
    print(result.content)

    print("\n" + "="*80)
    print(f"✓ Cost: ${result.metrics.cost:.4f}")
    print(f"✓ Duration: {result.metrics.duration_ms/1000:.1f}s")
    print(f"✓ Check: /home/ubuntu/JobInterviewPrep/jobs/jobs_{result.metadata.get('timestamp', 'today')}.csv")
    print("="*80)

if __name__ == "__main__":
    main()
