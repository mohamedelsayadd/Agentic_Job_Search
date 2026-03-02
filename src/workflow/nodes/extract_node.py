from langchain_core.prompts import ChatPromptTemplate
from src.models.agent_models import AgentState, AIJobSearchResult
from src.prompts import AIJobPrompts
from src.workflow.services.llm_factory import get_llms
import logging

logger = logging.getLogger(__name__)

_, parse_llm, _ = get_llms()


def extract_jobs_node(state: AgentState) -> AgentState:
    logger.info("Starting job extraction")
    try:
        search_results = state.get("search_results", [])

        if not search_results:
            logger.warning("No search results to extract from")
            return {
                "extracted_jobs": AIJobSearchResult(jobs=[]),
                "should_continue": False,
            }

        logger.info(f"Processing {len(search_results)} search results")

        formatted_results = "\n\n".join(
            [
                f"Result {i + 1}:\n"
                f"Title: {result.get('title', 'N/A')}\n"
                f"URL: {result.get('url', 'N/A')}\n"
                f"Content: {result.get('content', 'N/A')}\n"
                f"Raw Content: {(result.get('raw_content') or '')[:1200]}"
                for i, result in enumerate(search_results)
            ]
        )

        messages = ChatPromptTemplate.from_messages(
            [
                ("system", AIJobPrompts.PARSE_PROMPT.value),
                (
                    "user",
                    f"Extract AI job opportunities from these search results:\n\n{formatted_results}",
                ),
            ]
        )

        formated_messages = messages.format_messages()

        logger.info("Invoking LLM to extract structured job data")
        extracted_jobs = parse_llm.invoke(formated_messages)
        logger.info(f"Extraction completed, found {len(extracted_jobs.jobs)} jobs")
        logger.info(f"Type: {type(extracted_jobs)}, Content: {extracted_jobs}")

        return {
            "extracted_jobs": extracted_jobs,
            "should_continue": False,
            "messages": [formated_messages, extracted_jobs],
        }

    except Exception as e:
        logger.error(f"Job extraction failed: {e}")
        return {
            "extracted_jobs": AIJobSearchResult(jobs=[]),
            "should_continue": False,
            "error": f"Extraction failed: {str(e)}",
        }
