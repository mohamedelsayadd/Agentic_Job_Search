from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.services.LLMService import LLMFactory
from src.Agents.JobSearchAgent import prompts
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import ToolMessage
from state import AgentState
from operator import itemgetter
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLMFactory().create_llm_service(provider=os.getenv("MODEL_PROVIDER"))
parser = StrOutputParser()


# --- LCEL Chains ---
map_chain = prompts.MAP_PROMPT | llm | parser
reduce_chain = prompts.REDUCE_PROMPT | llm | parser


def map_reduce_page(page_html: str) -> str:
    """Run Map-Reduce on a single HTML page."""

    # 1. Chunk the page
    splitter = RecursiveCharacterTextSplitter(chunk_size=2500, chunk_overlap=200)
    chunks = splitter.split_text(page_html)[:8]  # Cap at 8 chunks

    # 2. MAP — extract job info from each chunk in parallel
    extractions = map_chain.batch(
        [{"chunk": chunk} for chunk in chunks],
        config={"max_concurrency": 4}   # parallel calls
    )

    # 3. Filter out empty chunks
    relevant = [e for e in extractions if "NO_JOB_INFO" not in e]

    if not relevant:
        return "NO_JOB_INFO"

    # 4. REDUCE — merge all extractions into one clean summary
    merged = reduce_chain.invoke({
        "extractions": "\n\n---\n\n".join(relevant)
    })

    return merged


def mapreduce_node(state: AgentState):
    """
    Picks up raw HTML pages from the last scrape_tool call,
    runs Map-Reduce extraction, injects clean results back as ToolMessage.
    """
    messages = state["messages"]

    # 1. Find the last ToolMessage from scrape_tool
    scrape_results = None
    last_tool_call_id = None

    for msg in reversed(messages):
        if hasattr(msg, "name") and msg.name == "scrape_tool":
            scrape_results = msg.content
            last_tool_call_id = msg.tool_call_id
            break

    if not scrape_results:
        return state

    # 2. Process each page
    all_job_summaries = []
    for page_html in scrape_results:
        try:
            summary = map_reduce_page(page_html)
            if "NO_JOB_INFO" not in summary:
                all_job_summaries.append(summary)
        except Exception as e:
            all_job_summaries.append(f"Failed to extract: {str(e)}")

    # 3. Replace raw ToolMessage with clean extracted data
    processed_message = ToolMessage(
        content=str(all_job_summaries),
        name="scrape_tool",
        tool_call_id=last_tool_call_id
    )

    updated_messages = [
        processed_message if (hasattr(msg, "tool_call_id") and msg.tool_call_id == last_tool_call_id)
        else msg
        for msg in messages
    ]

    return {"messages": updated_messages}