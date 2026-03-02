from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Literal, List, TypedDict, Annotated
from datetime import date
from langgraph.graph.message import add_messages


JobLevel = Literal["entry", "junior", "mid", "senior", "lead", "principal"]
EmploymentType = Literal["full-time", "part-time", "contract", "internship", "temporary"]
WorkMode = Literal["remote", "hybrid", "onsite"]


class AIJobOpportunity(BaseModel):
    role_name: str = Field(
        ...,
        description="Exact job title as written in the job posting."
    )
    
    source_url: HttpUrl = Field(
        ...,
        description="Direct URL to the job posting."
    )

    company_name: Optional[str] = Field(
        None,
        description="Company offering the job."
    )

    job_level: Optional[JobLevel] = Field(
        None,
        description="Normalized seniority level."
    )

    employment_type: Optional[EmploymentType] = Field(
        None,
        description="Normalized employment type if mentioned."
    )

    work_mode: Optional[WorkMode] = Field(
        None,
        description="Remote, hybrid, or onsite if specified."
    )

    country: Optional[str] = Field(
        None,
        description="Country where the job is located. Null if not specified."
    )

    city: Optional[str] = Field(
        None,
        description="City if explicitly mentioned."
    )

    salary_min: Optional[float] = Field(
        None,
        description="Minimum salary if available."
    )

    salary_max: Optional[float] = Field(
        None,
        description="Maximum salary if available."
    )

    currency: Optional[str] = Field(
        None,
        description="Salary currency (USD, EUR, etc.)."
    )

    required_skills: Optional[List[str]] = Field(
        default_factory=list,
        description="Key technical skills explicitly mentioned."
    )

    posted_date: Optional[date] = Field(
        None,
        description="Date job was posted if available."
    )


class AIJobSearchResult(BaseModel):
    jobs: List[AIJobOpportunity]
    
    
class AIJobSearchRouter(BaseModel):
    llm_decision: Literal["generate_query", "request_search_query"] = Field(
        ...,
        description="The decision made by the LLM router node."
    )

class AgentState(TypedDict):
    """State for the AI job search agent"""
    # Input
    messages: Annotated[list, add_messages]
    user_query: str
    request_search_query: str
    
    #route
    route : Optional[str]
    
    # search query
    search_query : Optional[str]
    
    # Search results
    search_results: Optional[List[dict]]
    
    # Extracted jobs
    extracted_jobs: Optional[AIJobSearchResult]
    
    # Control flow
    should_continue: bool
    error: Optional[str]