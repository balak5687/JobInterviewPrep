#!/usr/bin/env python3
"""
Job Search Agent - Find Senior Engineering Roles with Visa Sponsorship
Focus: Ireland & UK, 17+ years experience roles
"""

from strands import Agent, tool
from strands.models import BedrockModel
import json
import csv
from datetime import datetime
from typing import List, Dict
import os
import requests
from bs4 import BeautifulSoup

# Create output directory
os.makedirs('../jobs', exist_ok=True)

@tool
def save_job(job_data: dict) -> str:
    """Save job details to CSV file"""
    filename = f"../jobs/jobs_{datetime.now().strftime('%Y%m%d')}.csv"

    # Check if file exists to determine if we need headers
    file_exists = os.path.exists(filename)

    with open(filename, 'a', newline='', encoding='utf-8') as f:
        fieldnames = [
            'company', 'title', 'location', 'country',
            'visa_sponsorship', 'seniority_level', 'experience_required',
            'key_requirements', 'url', 'salary', 'found_date'
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow(job_data)

    return f"✓ Saved: {job_data['company']} - {job_data['title']}"


@tool
def fetch_jobs_from_url(url: str) -> str:
    """Fetch job listings from a job board URL and return the HTML content"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Return raw HTML - agent will parse it
        return response.text[:10000]  # Limit to first 10K chars to avoid token limits
    except Exception as e:
        return f"Error fetching URL: {str(e)}"


@tool
def analyze_job_description(job_text: str) -> dict:
    """Analyze job description to extract key information"""
    # This would typically call an LLM to extract structured data
    # For now, return a template
    return {
        'seniority_level': 'Senior',
        'experience_required': '15+ years',
        'visa_sponsorship': 'Likely',
        'key_skills': [],
        'leadership_required': True
    }


# Create the Job Search Agent
job_search_agent = Agent(
    model=BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-v1:0"
    ),
    name="SeniorJobSearchAgent",
    tools=[save_job, fetch_jobs_from_url],
    system_prompt="""You are an expert job search assistant specializing in
    senior engineering roles (Staff, Senior, Lead, Principal, Architect) in
    Ireland and the United Kingdom.

    Your expertise:
    - 17+ years experience roles
    - Tech leadership positions
    - Visa sponsorship opportunities
    - System design and architecture roles
    - Engineering management positions

    When analyzing jobs:
    1. Confirm it's truly senior-level (not just "senior" in title)
    2. Check for visa sponsorship mentions:
       - "visa sponsorship available"
       - "right to work" support
       - "relocation assistance"
       - "international candidates welcome"
    3. Look for leadership indicators:
       - Team leadership
       - Mentoring
       - Architecture decisions
       - Strategic planning
    4. Extract key requirements and tech stack
    5. Note company reputation and engineering culture

    Be selective - only recommend roles genuinely suitable for someone
    with 17 years of experience.

    For each job, extract:
    - Company name
    - Job title
    - Location (city, country)
    - Visa sponsorship (YES/LIKELY/NO/UNCLEAR)
    - Seniority level
    - Experience required
    - Key requirements (3-5 most important)
    - Salary range (if available)
    - URL to apply
    """
)

# Create Company Research Agent
company_research_agent = Agent(
    model=BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-v1:0"
    ),
    name="CompanyResearchAgent",
    system_prompt="""You are a company research specialist.

    For each company, research and provide:
    1. Company overview (size, industry, products)
    2. Engineering culture reputation
    3. History of visa sponsorship (known sponsor?)
    4. Recent news or funding
    5. Tech stack (if known)
    6. Interview process insights
    7. Salary ranges for senior roles
    8. Glassdoor rating (if available)

    Be factual and cite sources when possible.
    """
)


def search_jobs_manual(query: str, location: str) -> List[str]:
    """
    Manual job search URLs to check
    This simulates what the agent would search
    """

    # Generate search URLs for major job boards
    searches = []

    # Indeed Ireland
    searches.append({
        'board': 'Indeed.ie',
        'url': f'https://ie.indeed.com/jobs?q={query.replace(" ", "+")}+visa+sponsorship&l={location}',
        'focus': 'Ireland jobs'
    })

    # Indeed UK
    searches.append({
        'board': 'Indeed.co.uk',
        'url': f'https://www.indeed.co.uk/jobs?q={query.replace(" ", "+")}+visa+sponsorship&l={location}',
        'focus': 'UK jobs'
    })

    # Reed.co.uk (UK)
    searches.append({
        'board': 'Reed.co.uk',
        'url': f'https://www.reed.co.uk/jobs/{query.replace(" ", "-")}-jobs-in-{location.lower()}',
        'focus': 'UK jobs, has API'
    })

    # LinkedIn
    searches.append({
        'board': 'LinkedIn',
        'url': f'https://www.linkedin.com/jobs/search/?keywords={query.replace(" ", "%20")}&location={location}',
        'focus': 'Professional network'
    })

    # IrishJobs.ie
    searches.append({
        'board': 'IrishJobs.ie',
        'url': f'https://www.irishjobs.ie/jobs.aspx?Keywords={query.replace(" ", "+")}',
        'focus': 'Ireland focused'
    })

    # Jobs.ie
    searches.append({
        'board': 'Jobs.ie',
        'url': f'https://www.jobs.ie/job-search/{query.replace(" ", "-")}/in-ireland',
        'focus': 'Ireland focused'
    })

    return searches


def get_target_companies() -> List[Dict]:
    """
    Companies known to sponsor visas for senior engineers
    """
    companies = [
        # Ireland
        {'name': 'Google', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Meta', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Amazon', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Microsoft', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Stripe', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Indeed', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Workday', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'Salesforce', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'HubSpot', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},
        {'name': 'LinkedIn', 'location': 'Dublin', 'country': 'IE', 'known_sponsor': True},

        # UK
        {'name': 'Google', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Meta', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Amazon', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Microsoft', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Bloomberg', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'JPMorgan', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Goldman Sachs', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Revolut', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Monzo', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
        {'name': 'Deliveroo', 'location': 'London', 'country': 'UK', 'known_sponsor': True},
    ]
    return companies


def generate_search_report():
    """Generate a comprehensive search strategy report"""

    print("=" * 80)
    print("JOB SEARCH AGENT - SENIOR ENGINEERING ROLES WITH VISA SPONSORSHIP")
    print("Target: Ireland 🇮🇪 & UK 🇬🇧 | Experience: 17 years | Focus: System Design & Leadership")
    print("=" * 80)
    print()

    # Search queries
    queries = [
        "Senior Software Engineer",
        "Lead Software Engineer",
        "Principal Engineer",
        "Staff Engineer",
        "Engineering Manager",
        "Technical Lead",
        "Solution Architect",
        "Software Architect"
    ]

    locations = ["Dublin", "London", "Manchester", "Cork", "Galway"]

    print("📋 RECOMMENDED SEARCH QUERIES")
    print("-" * 80)
    for i, query in enumerate(queries, 1):
        print(f"{i}. {query} + 'visa sponsorship'")
    print()

    print("🌍 TARGET LOCATIONS")
    print("-" * 80)
    for location in locations:
        print(f"  • {location}")
    print()

    print("🔍 JOB BOARDS TO SEARCH")
    print("-" * 80)

    # Generate sample searches
    sample_searches = search_jobs_manual("Senior Software Engineer", "Dublin")
    for search in sample_searches:
        print(f"\n{search['board']}")
        print(f"  URL: {search['url']}")
        print(f"  Focus: {search['focus']}")
    print()

    print("🏢 TARGET COMPANIES (KNOWN VISA SPONSORS)")
    print("-" * 80)

    companies = get_target_companies()

    # Group by country
    ireland = [c for c in companies if c['country'] == 'IE']
    uk = [c for c in companies if c['country'] == 'UK']

    print("\n🇮🇪 Ireland:")
    for c in ireland:
        print(f"  • {c['name']} ({c['location']})")

    print("\n🇬🇧 United Kingdom:")
    for c in uk:
        print(f"  • {c['name']} ({c['location']})")
    print()

    print("💡 SEARCH STRATEGY")
    print("-" * 80)
    print("""
    1. DIRECT COMPANY SEARCHES (Most Effective)
       - Go directly to career pages of companies above
       - Example: careers.google.com, stripe.com/jobs
       - Filter: "visa sponsorship" or "relocation"

    2. JOB BOARD SEARCHES
       - Use queries above with "visa sponsorship" keyword
       - Check "remote" options (easier sponsorship)
       - Set alerts for new postings

    3. LINKEDIN ADVANCED SEARCH
       - Title: "Senior Engineer" OR "Lead Engineer" OR "Principal Engineer"
       - Location: Dublin OR London
       - Keywords: "visa sponsorship"
       - Company: (list target companies)

    4. RECRUITER OUTREACH
       - Connect with tech recruiters in Ireland/UK
       - Mention: 17 years experience, seeking visa sponsorship
       - Focus: System design, architecture, leadership
    """)

    print("\n📊 VISA SPONSORSHIP KEYWORDS TO LOOK FOR")
    print("-" * 80)
    keywords = [
        "✓ 'visa sponsorship available'",
        "✓ 'we sponsor work permits'",
        "✓ 'relocation assistance provided'",
        "✓ 'international candidates welcome'",
        "✓ 'right to work - we can help'",
        "✓ 'skilled worker visa'",
        "✓ 'critical skills visa' (Ireland)",
        "✗ 'must have right to work' (usually means NO sponsorship)",
        "✗ 'EU citizens only' (no sponsorship)"
    ]
    for kw in keywords:
        print(f"  {kw}")
    print()

    print("🎯 NEXT STEPS")
    print("-" * 80)
    print("""
    TODAY:
    1. Search 3 company career pages (Google, Stripe, Microsoft)
    2. Set up LinkedIn job alerts
    3. Search Indeed.ie and Reed.co.uk
    4. Save 10-20 interesting roles

    THIS WEEK:
    5. Apply to 5 top-match roles
    6. Research each company deeply
    7. Customize resume for each
    8. Prepare system design examples
    """)
    print()

    # Save to file
    with open('../jobs/search_strategy.txt', 'w') as f:
        f.write("Job Search Strategy - Senior Roles with Visa Sponsorship\n")
        f.write("=" * 80 + "\n\n")
        f.write("Target Companies:\n")
        for c in companies:
            f.write(f"  {c['name']} - {c['location']}, {c['country']}\n")
        f.write(f"\nGenerated: {datetime.now()}\n")

    print(f"✓ Search strategy saved to: jobs/search_strategy.txt")
    print()


if __name__ == "__main__":
    print("\n🤖 Initializing Job Search Agent...\n")

    # Generate search report
    generate_search_report()

    print("=" * 80)
    print("AGENT READY FOR INTERACTIVE USE")
    print("=" * 80)
    print("""
    The agent is ready to help you:

    1. Analyze job descriptions you find
    2. Extract key requirements
    3. Assess visa sponsorship likelihood
    4. Match roles to your 17 years experience
    5. Research companies

    Example usage:

    >>> result = job_search_agent.send('''
    ... Analyze this job description:
    ... [paste job description here]
    ...
    ... Tell me:
    ... 1. Is it truly senior-level for 17 years experience?
    ... 2. Visa sponsorship likelihood?
    ... 3. Key requirements I should highlight?
    ... 4. Any red flags?
    ... ''')
    """)
