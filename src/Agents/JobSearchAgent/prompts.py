from langchain_core.prompts import ChatPromptTemplate

MAP_PROMPT = ChatPromptTemplate.from_template("""
You are extracting software job information from a webpage chunk.
Extract ONLY job-relevant details you find:
- Job title
- Company name  
- Location / Remote policy
- Salary / Compensation
- Required tech stack
- Key responsibilities (max 5)
- Key requirements (max 5)

If this chunk contains no job info, return "NO_JOB_INFO".

Chunk:
{chunk}
""")

REDUCE_PROMPT = ChatPromptTemplate.from_template("""
Merge these job detail extractions from different chunks of the SAME page
into one clean, structured JSON summary. Remove duplicates.

Extractions:
{extractions}

Return format:
{{
  "job_title": "",
  "company": "",
  "location": "",
  "salary": "",
  "tech_stack": [],
  "responsibilities": [],
  "requirements": [],
}}
""")