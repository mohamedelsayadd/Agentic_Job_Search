from src.Agents.workflow import Workflow

workflow = Workflow()


graph = workflow.build_workflow()


initial_state = {
    "user_query": "AI Engineer Jobs in Egypt",  # Must be set at runtime
    "optimized_query": None,
    "URLs": None,
    "scraped_jobs": None,
    "final_response": None,
    "messages": [],
    "current_step": "start",  # Explicit workflow entry point
    "error": None,
}

workflow.run_workflow(state=initial_state, graph=graph)
