#!/usr/bin/env python3
"""
Job Search Agent using Claude Code Sub-Agent
This uses Claude Code's Agent tool to do the actual job searching
"""

import csv
from datetime import datetime
import os

# Create output directory
os.makedirs('../jobs', exist_ok=True)

def save_job_to_csv(job_data):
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

        # Fill missing fields with defaults
        for field in fieldnames:
            if field not in job_data:
                job_data[field] = ''

        job_data['found_date'] = datetime.now().strftime('%Y-%m-%d')
        writer.writerow(job_data)

    return f"✓ Saved: {job_data.get('company', 'Unknown')} - {job_data.get('title', 'Unknown')}"


def search_jobs_on_indeed_ireland():
    """
    Use Claude Code Agent to fetch and parse Indeed Ireland jobs
    """

    indeed_url = "https://ie.indeed.com/jobs?q=Senior+Software+Engineer+visa+sponsorship&l=Dublin"

    prompt = f"""
    I need you to help me find senior engineering jobs with visa sponsorship in Ireland.

    Task:
    1. Use the WebFetch tool to fetch this URL: {indeed_url}
    2. Analyze the HTML/text and extract job listings
    3. For each job found, identify:
       - Company name
       - Job title
       - Location
       - Link to job posting
       - Any mention of visa sponsorship keywords:
         * "visa sponsorship"
         * "relocation assistance"
         * "international candidates welcome"
         * "right to work support"
    4. Filter for TRULY senior roles (15+ years experience indicators):
       - Principal, Staff, Lead, Senior titles
       - Architecture responsibilities
       - Team leadership mentions
       - System design requirements

    5. For each qualifying job, return in this exact JSON format:
    {{
        "company": "Company Name",
        "title": "Job Title",
        "location": "Dublin",
        "country": "Ireland",
        "visa_sponsorship": "YES/LIKELY/UNCLEAR",
        "seniority_level": "Senior/Lead/Principal/Staff",
        "experience_required": "15+ years / unclear",
        "key_requirements": "Key skills listed",
        "url": "full job URL",
        "salary": "if mentioned"
    }}

    Find at least 5-10 senior-level positions. Focus on quality over quantity.
    """

    return prompt


if __name__ == "__main__":
    print("\n🔍 JOB SEARCH AGENT - Using Claude Code Sub-Agent")
    print("=" * 80)
    print("Target: Senior Engineering Roles in Ireland with Visa Sponsorship")
    print("Source: Indeed.ie")
    print("=" * 80)
    print()

    prompt = search_jobs_on_indeed_ireland()

    print("📋 Agent Task:")
    print(prompt)
    print()
    print("=" * 80)
    print("To execute this search:")
    print("1. Copy the prompt above")
    print("2. Paste it into Claude Code")
    print("3. Claude Code will fetch the jobs and extract the data")
    print("4. Save the results to CSV using the save_job_to_csv() function")
    print("=" * 80)
