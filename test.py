import json
import os
from typing import List, TypedDict, Optional
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END

# 1. Define the State
class AgentState(TypedDict):
    company: str
    industry: Optional[str]
    size: Optional[str]
    contacts: List[str]
    email_en: Optional[str]
    email_ar: Optional[str]
    success: bool

# 2. Mock Search Tool
def mock_search_tool(company: str):
    db = {"NVIDIA": {"industry": "AI/Hardware", "size": "30k", "contacts": ["Jensen Huang"]}}
    return db.get(company.upper())

# 3. Define the LLM Node
def writer_node(state: AgentState):
    print(f"--- Generating Bilingual Outreach for {state['company']} ---")
    
    # Initialize the LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7)
    
    # We use a system prompt to define the persona and the bilingual requirement
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a professional sales assistant. Create a short outreach email in English and its translation in Arabic."),
        ("human", "Company: {company}\nIndustry: {industry}\nContact: {contact}")
    ])
    
    # We use .with_structured_output to force the LLM to return valid JSON
    class EmailOutput(TypedDict):
        email_en: str
        email_ar: str

    structured_llm = llm.with_structured_output(EmailOutput)
    chain = prompt | structured_llm
    
    # Run the LLM
    res = chain.invoke({
        "company": state["company"],
        "industry": state["industry"],
        "contact": state["contacts"][0] if state["contacts"] else "Team"
    })
    
    return {
        "email_en": res["email_en"],
        "email_ar": res["email_ar"]
    }

# 4. Define Research Node
def research_node(state: AgentState):
    res = mock_search_tool(state['company'])
    if not res:
        return {"success": False}
    return {**res, "success": True}

# 5. Build the Graph
workflow = StateGraph(AgentState)

workflow.add_node("researcher", research_node)
workflow.add_node("writer", writer_node)

workflow.set_entry_point("researcher")

# Conditional logic: If company not found, go to END, else go to writer
workflow.add_conditional_edges(
    "researcher",
    lambda x: "writer" if x["success"] else END
)
workflow.add_edge("writer", END)

app = workflow.compile()

# --- Run ---
result = app.invoke({"company": "Nvidia"})
print(json.dumps(result, indent=2, ensure_ascii=False))

# This code is Generated with Antigravity with me: Mohamed Elsayad