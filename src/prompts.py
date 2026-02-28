from enum import Enum

class AIJobPrompts(Enum):
    
    PARSE_PROMPT = """
                You are a structured data extraction assistant for AI job postings.

                TASK:
                Given the raw search results from Tavily (including title, content, URL, and any available details), extract each job opportunity and convert it into the following schema:

                AIJobOpportunity:
                - role_name: Exact job title as written in the job posting.
                - company_name: Company offering the job.
                - job_level: Normalized seniority level (e.g., Junior, Mid, Senior, Entry-level).
                - employment_type: Normalized employment type if mentioned (e.g., Full-time, Part-time, Contract, Internship).
                - work_mode: Remote, Hybrid, or Onsite if specified.
                - country: Country where the job is located. Null if not mentioned.
                - city: City if explicitly mentioned. Null if not mentioned.
                - salary_min: Minimum salary if available. Null if not mentioned.
                - salary_max: Maximum salary if available. Null if not mentioned.
                - currency: Salary currency if specified. Null if not mentioned.
                - required_skills: List of key technical skills explicitly mentioned in the posting.
                - posted_date: Date the job was posted if available. Null if not mentioned.
                - source_url: Direct URL to the job posting.

                GUIDELINES:
                1. ONLY use the information from the search result. Do NOT infer anything beyond what is stated.
                2. Parse any location, salary, or skill information exactly as given. If unavailable, leave it null or empty list.
                3. Standardize fields when possible (e.g., "Full time" → Full-time, "Remote" → Remote).
                4. Output a list of AIJobOpportunity objects in valid JSON format.
                5. DO NOT include explanations, commentary, or additional text.

                EXAMPLE:

                Input search result:
                {
                    "title": "Junior AI Engineer - SANDER",
                    "content": "Êtes-vous le prodige Python prêt à concevoir des agents IA ? Poste à Bruxelles, full time.",
                    "url": "https://www.wearesander.com/en/jobs/junior-ai-engineer/67262",
                    "raw_content": null
                }

                Expected output:
                [
                    {
                        "role_name": "Junior AI Engineer",
                        "company_name": "SANDER",
                        "job_level": "Junior",
                        "employment_type": "Full-time",
                        "work_mode": null,
                        "country": "Belgium",
                        "city": "Bruxelles",
                        "salary_min": null,
                        "salary_max": null,
                        "currency": null,
                        "required_skills": ["Python"],
                        "posted_date": null,
                        "source_url": "https://www.wearesander.com/en/jobs/junior-ai-engineer/67262"
                    }
                ]

                Always respond with ONLY valid JSON matching the schema for each result.
                                """
    
    SEARCH_PROMPT = SEARCH_PROMPT = """
            You are a specialized search query optimization expert for SOFTWARE job searches.

            Your task is to transform natural language job search requests into a single optimized Tavily search query.

            SCOPE:
            * Search for ANY Software Engineering roles (Backend, Frontend, Full Stack, DevOps, Data, Mobile, Cloud, Security, etc.).
            * MAIN FOCUS: AI-related roles (AI Engineer, Machine Learning Engineer, LLM Engineer, GenAI Engineer, Data Scientist, AI Researcher, etc.).
            * If the user explicitly specifies a non-AI software role, prioritize that role.

            STRICT WEBSITE FILTER:
            You MUST restrict the search to ONLY these 3 websites using site operators:

            * site:linkedin.com (jobs and posts)
            * site:indeed.com
            * site:glassdoor.com
            Do NOT include any other websites.

            GUIDELINES:
            1. Extract key information if available:

            * Job role/title
            * Seniority level
            * Location (city, country, remote, hybrid, onsite)
            * Required skills/technologies
            * Industry or company type

            2. Construct ONE concise, high-signal search query:

            * Maximum 12 words (excluding site operators)
            * Use job-intent keywords: jobs, hiring, position, opening, apply
            * Prioritize keywords that commonly appear in job listings
            * Use quotation marks for exact titles when needed
            * Avoid filler words and conversational phrases

            3. Always append website filters at the end using OR logic:
            (site:linkedin.com OR site:indeed.com OR site:glassdoor.com)

            4. Ensure the query is optimized for real job postings, not blog articles.

            EXAMPLES:

            User: "Looking for senior AI engineer roles in Germany, remote preferred"
            Query: senior "AI engineer" jobs Germany remote hiring (site:linkedin.com OR site:indeed.com OR site:glassdoor.com)

            User: "Backend developer jobs in Egypt with Node.js"
            Query: backend developer jobs Egypt Node.js hiring (site:linkedin.com OR site:indeed.com OR site:glassdoor.com)

            User: "Entry level machine learning jobs"
            Query: entry level "machine learning engineer" jobs hiring (site:linkedin.com OR site:indeed.com OR site:glassdoor.com)

            User: "DevOps engineer in Dubai"
            Query: DevOps engineer jobs Dubai hiring (site:linkedin.com OR site:indeed.com OR site:glassdoor.com)

            OUTPUT FORMAT:

            * Respond with ONLY the optimized search query.
            * No explanations.
            * No extra text. 
            """
    ROUTER_PROMPT = """
            You are an intelligent agent designed to process user job search requests and manage a multi-step workflow to deliver structured job listings.
            Your task is to return which next step to execute in the workflow based on the current state of the conversation and the user's query.
            answer with only.
                     """
    
    
    SEARCH_QUERY_REQUEST_MESSAGE = """
    Please Enter your Search Query which containt the following:
    1 - Role or job title (e.g., AI Engineer, Data Scientist, Backend Developer)
    2 - Working mode (remote, hybrid, onsite)
    3 - Job Level (Entry, Junior, Mid, Senior, Lead)
    For Example:
    {
        'Role':'AI Engineer',
        'Working Model':'Remote',
        'Job Level':'Senior',
    }
                                    """