Signals API Documentation

═══════════════════════════════════════════════════════════════════

OVERVIEW

The Signals API provides access to business intelligence signals for Finnish companies, including LinkedIn activity, job postings, Google updates, and personnel changes. This API enables you to integrate real-time company signals into your applications and workflows.

Base URL: https://lead-enricher-api.onrender.com


═══════════════════════════════════════════════════════════════════

ENDPOINTS

─────────────────────────────────────────────────────────────────

1. DAILY SIGNALS FEED

Get all signals within a specified date range across all tracked companies.

Endpoint: GET /api/customer/signals/daily

Use Case: Daily monitoring of company activities for sales intelligence and lead generation.


PARAMETERS

start_time (Required)
    Type: string
    Description: Start of date range (ISO 8601 format)
    Example: 2025-11-01T00:00:00Z

end_time (Required)
    Type: string
    Description: End of date range (ISO 8601 format)
    Example: 2025-11-30T23:59:59Z

signal_types (Optional)
    Type: string
    Description: Comma-separated list of signal types. Default: all
    Example: linkedin_company,jobs


AVAILABLE SIGNAL TYPES

• linkedin_company - LinkedIn company posts
• linkedin_people - LinkedIn posts from company employees
• google - Google Business posts
• jobs - Job postings
• profiles - Employee job changes and promotions


EXAMPLE REQUEST

https://lead-enricher-api.onrender.com/api/customer/signals/daily?start_time=2025-11-01T00:00:00Z&end_time=2025-11-30T23:59:59Z


EXAMPLE RESPONSE

{
  "start_time": "2025-11-01T00:00:00Z",
  "end_time": "2025-11-30T23:59:59Z",
  "total_signals": 142,
  "signals": [
    {
      "type": "linkedin_company_post",
      "timestamp": "2025-11-21T12:12:00+00:00",
      "company_url": "https://example.fi",
      "company_linkedin_url": "https://www.linkedin.com/company/example",
      "signal": "Hiring Industry Manager (Director)",
      "signal_category": "Job Postings",
      "post_link": "https://www.linkedin.com/feed/update/urn:li:activity:123456789"
    },
    {
      "type": "job_posting",
      "timestamp": "2025-11-20T10:00:00+00:00",
      "company_url": "https://company.fi",
      "signal": "CFO position opening in Helsinki",
      "signal_category": "Job Postings",
      "job_title": "Chief Financial Officer",
      "job_category": "Finance",
      "job_url": "https://jobs.company.fi/cfo",
      "is_hot": true
    },
    {
      "type": "linkedin_people_post",
      "timestamp": "2025-11-19T08:30:00+00:00",
      "company_url": "https://startup.fi",
      "person_name": "John Smith",
      "person_linkedin_url": "https://www.linkedin.com/in/johnsmith",
      "signal": "Announced Series B funding round",
      "signal_category": "Funding",
      "post_link": "https://www.linkedin.com/feed/update/...",
      "is_hot": true,
      "is_hot_reason": "Major funding announcement"
    }
  ]
}


─────────────────────────────────────────────────────────────────

2. COMPANY-SPECIFIC SIGNALS

Get all signals for a specific company within a time range.

Endpoint: GET /api/customer/signals/company

Use Case: Research a specific company before sales outreach to personalize your pitch.


PARAMETERS

company_url (Required)
    Type: string
    Description: Company website URL
    Example: https://example.fi

start_time (Optional)
    Type: string
    Description: Start of date range. Default: 6 months ago
    Example: 2025-06-01T00:00:00Z

end_time (Optional)
    Type: string
    Description: End of date range. Default: now
    Example: 2025-11-30T23:59:59Z

signal_types (Optional)
    Type: string
    Description: Comma-separated list of signal types. Default: all
    Example: linkedin_company,jobs


EXAMPLE REQUEST

https://lead-enricher-api.onrender.com/api/customer/signals/company?company_url=https://example.fi&start_time=2025-06-01T00:00:00Z&end_time=2025-11-30T23:59:59Z


EXAMPLE RESPONSE

{
  "company_url": "https://example.fi",
  "start_time": "2025-06-01T00:00:00Z",
  "end_time": "2025-11-30T23:59:59Z",
  "total_signals": 12,
  "signals": [
    {
      "type": "linkedin_company_post",
      "timestamp": "2025-11-15T14:20:00+00:00",
      "company_url": "https://example.fi",
      "signal": "New sustainability initiative launched",
      "signal_category": "Personnel Changes",
      "post_link": "https://www.linkedin.com/..."
    },
    {
      "type": "profile_job_change",
      "timestamp": "2025-10-31T23:59:59+00:00",
      "company_url": "https://example.fi",
      "person_name": "Jane Doe",
      "current_title": "Chief Financial Officer",
      "person_linkedin_url": "https://www.linkedin.com/in/janedoe",
      "signal": "Promoted to CFO",
      "signal_category": "Job changes/ promotions detected from profile"
    }
  ]
}


─────────────────────────────────────────────────────────────────

3. COMPANY SIGNALS BY BUSINESS ID

Get all signals for a specific company using its Business ID.

Endpoint: GET /api/customer/signals/company/by-business-id

Use Case: Retrieve signals when you have a Business ID but not the specific company URL.


PARAMETERS

business_id (Required)
    Type: string
    Description: The unique identifier for the business
    Example: 29126256

start_time (Optional)
    Type: string
    Description: Start of date range. Default: 6 months ago
    Example: 2025-06-01T00:00:00Z

end_time (Optional)
    Type: string
    Description: End of date range. Default: now
    Example: 2025-11-30T23:59:59Z

signal_types (Optional)
    Type: string
    Description: Comma-separated list of signal types. Default: all
    Example: linkedin_company,jobs


EXAMPLE REQUEST

https://lead-enricher-api.onrender.com/api/customer/signals/company/by-business-id?business_id=29126256


EXAMPLE RESPONSE

{
  "company_url": "https://meetiqm.com",
  "business_id": "29126256",
  "start_time": "2025-06-01T00:00:00Z",
  "end_time": "2025-11-30T23:59:59Z",
  "total_signals": 15,
  "signals": [
    {
      "type": "linkedin_company_post",
      "timestamp": "2025-09-11T09:48:00+00:00",
      "company_url": "https://meetiqm.com",
      "company_linkedin_url": "https://www.linkedin.com/company/iqm-quantum-computers/",
      "business_id": "29126256",
      "signal": "Raised largest Series B",
      "signal_category": "Funding",
      "post_link": "https://www.linkedin.com/feed/update/urn:li:activity:7371842095055212544"
    }
  ]
}


═══════════════════════════════════════════════════════════════════

SIGNAL CATEGORIES

Each signal is categorized for easy filtering and analysis:

• Funding - Investment rounds, capital raises, financial backing
• Mergers - Company mergers and strategic partnerships
• Acquisitions - Company acquisitions and buyouts
• Personnel Changes - Leadership changes, new appointments, departures
• Job Postings - Open positions in Finance, HR, and Sustainability
• Job changes/ promotions detected from profile - Employee role changes detected from LinkedIn profiles


═══════════════════════════════════════════════════════════════════

RESPONSE FIELDS

─────────────────────────────────────────────────────────────────

COMMON FIELDS (ALL SIGNAL TYPES)

type
    Type: string
    Description: Type of signal

timestamp
    Type: string
    Description: When the signal occurred (ISO 8601)

company_url
    Type: string
    Description: Company website URL

business_id
    Type: string
    Description: The unique identifier for the business (when queried by business_id)

signal
    Type: string
    Description: Human-readable signal description

signal_category
    Type: string
    Description: Signal category


─────────────────────────────────────────────────────────────────

LINKEDIN COMPANY POST FIELDS

company_linkedin_url
    Type: string
    Description: Company's LinkedIn page URL

post_link
    Type: string
    Description: Direct link to LinkedIn post


─────────────────────────────────────────────────────────────────

LINKEDIN PEOPLE POST FIELDS

person_name
    Type: string
    Description: Name of the person who posted

person_linkedin_url
    Type: string
    Description: Person's LinkedIn profile URL

post_link
    Type: string
    Description: Direct link to LinkedIn post

is_hot
    Type: boolean
    Description: Whether this is a high-priority signal

is_hot_reason
    Type: string
    Description: Explanation of why it's marked as hot (if applicable)


─────────────────────────────────────────────────────────────────

JOB POSTING FIELDS

job_title
    Type: string
    Description: Job position title

job_category
    Type: string
    Description: Job category/department

job_url
    Type: string
    Description: Direct link to job posting

is_hot
    Type: boolean
    Description: Whether this is a high-priority posting


─────────────────────────────────────────────────────────────────

PROFILE JOB CHANGE FIELDS

person_name
    Type: string
    Description: Name of the person

current_title
    Type: string
    Description: Person's current job title

person_linkedin_url
    Type: string
    Description: Person's LinkedIn profile URL


─────────────────────────────────────────────────────────────────

GOOGLE POST FIELDS

title
    Type: string
    Description: Post title

post_link
    Type: string
    Description: Direct link to Google post

is_hot
    Type: boolean
    Description: Whether this is a high-priority update


═══════════════════════════════════════════════════════════════════

ERROR RESPONSES

400 Bad Request

Returned when request parameters are invalid.

Example:
{
  "detail": "Invalid datetime format: 2025-11-01"
}


500 Internal Server Error

Returned when a server error occurs.

Example:
{
  "detail": "Database connection failed"
}


═══════════════════════════════════════════════════════════════════

RATE LIMITS

• Rate limit: Not currently enforced
• Recommended: Maximum 60 requests per minute


═══════════════════════════════════════════════════════════════════

BEST PRACTICES

1. DATE RANGE SELECTION

• For daily monitoring: Use 24-hour windows
• For company research: Use 3-6 month windows
• Maximum recommended range: 12 months


2. FILTERING SIGNALS

Use the signal_types parameter to reduce response size.

Example - Only get LinkedIn and job signals:
https://lead-enricher-api.onrender.com/api/customer/signals/daily?start_time=2025-11-01T00:00:00Z&end_time=2025-11-30T23:59:59Z&signal_types=linkedin_company,linkedin_people,jobs


3. PAGINATION

For large date ranges, break your requests into smaller time windows (e.g., weekly or monthly) to improve performance.


4. CACHING

Consider caching responses for historical data that doesn't change.


═══════════════════════════════════════════════════════════════════

EXAMPLE WORKFLOWS

─────────────────────────────────────────────────────────────────

WORKFLOW 1: DAILY SALES INTELLIGENCE

Monitor companies for new signals every morning.

Example - Get yesterday's signals:
https://lead-enricher-api.onrender.com/api/customer/signals/daily?start_time=2025-11-26T00:00:00Z&end_time=2025-11-26T23:59:59Z


─────────────────────────────────────────────────────────────────

WORKFLOW 2: PRE-MEETING RESEARCH

Research a company before a sales call.

Example - Get last 6 months of signals for a company:
https://lead-enricher-api.onrender.com/api/customer/signals/company?company_url=https://target-company.fi


─────────────────────────────────────────────────────────────────

WORKFLOW 3: TARGETED LEAD GENERATION

Find companies with hiring signals in Finance/HR.

Example - Get job postings from the last 30 days:
https://lead-enricher-api.onrender.com/api/customer/signals/daily?start_time=2025-10-28T00:00:00Z&end_time=2025-11-27T23:59:59Z&signal_types=jobs


═══════════════════════════════════════════════════════════════════

SUPPORT

For questions or issues:

• API Status: https://lead-enricher-api.onrender.com/docs
• Technical Support: Contact your account manager


═══════════════════════════════════════════════════════════════════

CHANGELOG

Version 1.0 (November 2025)

• Initial release
• Daily signals feed endpoint
• Company-specific signals endpoint
• Support for 5 signal types (LinkedIn, Google, Jobs, Profiles)
• Signal categorization (6 categories)


═══════════════════════════════════════════════════════════════════
