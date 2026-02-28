# Workflow module for AI Job Opportunity search and extraction
# This module defines a LangGraph-based workflow that:
# 1. Generates search queries from user input
# 2. Searches for job listings
# 3. Extracts structured job data using LLM

from langgraph.graph import StateGraph,START,END
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
from models.agent_models import AIJobOpportunity, AIJobSearchResult,AIJobSearchRouter, AgentState
from Search import SearchService
from prompts import AIJobPrompts
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv()

# Configure logging to output timestamps, logger name, level, and message
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# Workflow class that orchestrates the job search and extraction process
# Uses LangGraph StateGraph for managing the pipeline
class Workflow:
    def __init__(self):
        # Initialize the search service for performing web searches
        self.search_service = SearchService()
        # LLM for generating search queries (higher temperature for creativity)
        self.search_llm = ChatOllama(model="gpt-oss:120b-cloud", temperature=0.7)
        # LLM for formatting/parsing job data (lower temperature for accuracy)
        self.parse_llm = ChatOllama(model="gpt-oss:120b-cloud", temperature=0.2).with_structured_output(AIJobSearchResult)
        # LLM for routing decisions (lower temperature for accuracy)
        self.router_llm = ChatOllama(model="gpt-oss:120b-cloud", temperature=0.0).with_structured_output(AIJobSearchRouter)
        # Build and compile the workflow graph
        self.workflow = self.build_workflow()
    
    
    def router_node(self, state: AgentState):
        """
        Node to switch between different user query types (general message vs search request)
        """
        logger.info("Switching user query type if needed")
        # In this implementation, we treat all user messages the same way
        # This is a placeholder for potential future logic to handle different message types
        
        messages = ChatPromptTemplate.from_messages([
            ("system", AIJobPrompts.ROUTER_PROMPT.value),
            ("user", state.get("user_query", ""))
        ])
        
        formated_messages = messages.format_messages()
        
        llm_router_decesion = self.router_llm.invoke(
           formated_messages
        ).content.strip()
        
        return {
            **state,
            "route": llm_router_decesion,
            "messages": [formated_messages],
            "should_continue": True,  # Always continue after routing decision
        }
    
    def request_search_query_node(self, state: AgentState):
        """
        ndoe for ask the user for a search query if the initial message is GeneralMessage instead of SearchRequest
        """
        return {
            **state,
            "request_search_query": AIJobPrompts.SEARCH_QUERY_REQUEST_MESSAGE.value,
            "should_continue": False,  # Stop the workflow until we get the search query
        }

    # Node 1: Generate a search query from the user's natural language input
    # Uses a prompt template to convert user query into an optimized search query
    def generate_search_query_node(self, state: AgentState):
        logger.info("Starting search query generation")

        # Retrieve the user's original query from the state
        user_query = state.get("user_query")
        logger.info(f"User query: {user_query}")

        # Create a prompt using the system prompt and user query
        messages = ChatPromptTemplate.from_messages(
            [("system", AIJobPrompts.SEARCH_PROMPT.value), ("user", user_query)]
        )

        # Format the prompt with the actual user query
        formated_messages = messages.format_messages()

        try:
            logger.info("Invoking search LLM to generate query")
            # Call the LLM to generate an optimized search query
            response = self.search_llm.invoke(formated_messages)
            # Extract and clean the generated query
            search_query = response.content.strip()
            logger.info(f"Generated search query: {search_query}")

            # Return updated state with the generated query
            return {
                **state,
                "search_query": search_query,
                "should_continue": True,
                "error": None,
                "messages": [response],
            }

        except Exception as e:
            logger.error(f"Failed to generate search query: {e}")
            # Fallback to using the original user query if LLM fails
            return {
                **state,
                "search_query": state.get("user_query"),
                "should_continue": True,
                "error": e,
            }

        except Exception as e:
            # Duplicate exception handler (redundant code)
            return {
                **state,
                "search_query": state.get("user_query"),
                "should_continue": True,
                "error": e,
            }

    # Node 2: Execute the job search using the generated query
    # Calls the SearchService to perform web search
    def search_jobs_node(self, state: AgentState):
        logger.info("Starting job search")
        try:
            # Use generated search query, fallback to user query if not available
            search_query = state.get("search_query", state.get("user_query"))
            logger.info(f"Executing search for query: {search_query}")
            # Perform the search using the search service
            search_result = self.search_service.search(search_query)

            # Count the number of results returned
            results_count = len(search_result.get("results", []))
            logger.info(f"Search completed, found {results_count} results")

            # Return state with search results
            return {
                **state,
                "search_results": search_result.get("results", []),
                "should_continue": True,
                "error": None,
            }

        except Exception as e:
            logger.error(f"Job search failed: {e}")
            # Return empty results and stop the workflow on failure
            return {**state, "search_results": [],
                    "should_continue": False,
                    "error": e}

    # Node 3: Extract structured job data using LLM with structured output
    def extract_jobs_node(self, state: AgentState) -> AgentState:
        """
        Node 3: Extract structured job data using LLM with structured output
        """
        logger.info("Starting job extraction")
        try:
            # Use structured output with Pydantic model
            # This ensures the LLM returns data in the exact format we need

            # Prepare search results content
            # Get search results from state (note: key is "search_result" not "search_results")
            search_results = state.get("search_results", [])

            if not search_results:
                logger.warning("No search results to extract from")
                return {
                    **state,
                    "extracted_jobs": AIJobSearchResult(jobs=[]),
                    "should_continue": False,
                }

            logger.info(f"Processing {len(search_results)} search results")

            # Format search results for the LLM
            # Create a readable string representation of each result
            formatted_results = "\n\n".join(
                [
                    f"Result {i + 1}:\n"
                    f"Title: {result.get('title', 'N/A')}\n"
                    f"URL: {result.get('url', 'N/A')}\n"
                    f"Content: {result.get('content', 'N/A')}\n"
                    f"Raw Content: {(result.get('raw_content') or '')[:1200]}"  # Handle None safely
                    for i, result in enumerate(search_results)
                ]
            )

            # Create messages
            # System message provides instructions for extraction
            # Human message contains the search results to process
            messages = ChatPromptTemplate.from_messages(messages).format_messages([
                ("system", AIJobPrompts.PARSE_PROMPT.value),
                ("user", f"Extract AI job opportunities from these search results:\n\n{formatted_results}")
            ])
            
            formated_messages = messages.format_messages()

            # Get structured output
            # Invoke the LLM with structured output to get typed job data
            logger.info("Invoking LLM to extract structured job data")
            extracted_jobs = self.parse_llm.invoke(formated_messages)
            logger.info(f"Extraction completed, found {len(extracted_jobs.jobs)} jobs")

            # Return state with extracted jobs
            return {
                **state,
                "extracted_jobs": extracted_jobs,
                "should_continue": False,
                "messages":[formated_messages, extracted_jobs],
            }

        except Exception as e:
            logger.error(f"Job extraction failed: {e}")
            # Return empty results on failure
            return {
                **state,
                "extracted_jobs": AIJobSearchResult(jobs=[]),
                "should_continue": False,
                "error": f"Extraction failed: {str(e)}",
            }
    
    
    def should_continue_generate_search_query(self, state: AgentState) -> str:
        """
        Determines whether to continue to search after query generation
        """
        if state.get("should_continue", False) and state.get("search_query"):
            return "generate_query"
        else:
            return END

    # Conditional edge function: decides whether to proceed to search after query generation
    # Returns "search" to continue or END to terminate
    def should_continue_to_search(self, state: AgentState) -> str:
        """
        Determines whether to continue to search after query generation
        """
        if state.get("should_continue", False) and state.get("search_query"):
            return "search"
        else:
            return END

    # Conditional edge function: decides whether to proceed to extraction after search
    # Returns "extract" to continue or END to terminate
    def should_continue_to_extract(self, state: AgentState) -> str:
        """
        Determines whether to continue to extraction after search
        """
        if state.get("should_continue", False) and state.get("search_results"):
            return "extract"
        else:
            return END

    # Build the LangGraph workflow
    # Defines the nodes, edges, and flow of the application
    def build_workflow(self):
        # Create a new StateGraph with AgentState as the state type
        self.workflow = StateGraph(AgentState)

        # Add nodes to the workflow
        # Each node represents a step in the pipeline
        self.workflow.add_node("router", self.router_node)
        self.workflow.add_node("request_search_query", self.request_search_query_node)
        self.workflow.add_node("generate_query", self.generate_search_query_node)
        self.workflow.add_node("search", self.search_jobs_node)
        self.workflow.add_node("extract", self.extract_jobs_node)


        self.workflow.add_conditional_edges(
            "router",
            lambda state: state.get("route"),
            {"generate_query": "generate_query",
             "request_search_query": "request_search_query"},
        )
        
        # Add conditional edge from generate_query to search or END
        # Based on whether the query was successfully generated
        self.workflow.add_conditional_edges(
            "generate_query",
            self.should_continue_to_search,
            {"search": "search", END: END},
        )

        # After search, decide whether to extract or end
        # Based on whether search returned results
        self.workflow.add_conditional_edges(
            "search", self.should_continue_to_extract, {"extract": "extract", END: END}
        )

        # Add final edge from extract to END
        self.workflow.add_edge(START, "router")
        self.workflow.add_edge("extract", END)
        self.workflow.add_edge("request_search_query", END)

        # Compile the workflow into a runnable graph
        graph = self.workflow.compile()
        return graph
