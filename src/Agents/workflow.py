from langgraph.graph import StateGraph, START, END
from .state import AgentState
from .QueryOptimizerAgent import QueryOptimizerAgent
from .FormatterAgent import FormatterAgent
from .JobSearchAgent.tools import search_tool, scrape_tool


class Workflow:
    def __init__(self):
        self.workflow = StateGraph(AgentState)
        self.query_optimization_agent = QueryOptimizerAgent()
        self.formatter_agent = FormatterAgent()

    def build_workflow(self):
        
        self.workflow.add_node("query_optimization", self.query_optimization_agent.optimize)
        self.workflow.add_node("search", search_tool)
        self.workflow.add_node("scrape", scrape_tool)
        self.workflow.add_node("formatter", self.formatter_agent.format)

        self.workflow.add_edge(START, "query_optimization")
        self.workflow.add_edge("query_optimization", "search")
        self.workflow.add_edge("search", "scrape")
        self.workflow.add_edge("scrape", "formatter")
        self.workflow.add_edge("formatter", END)

        graph = self.workflow.compile()
        return graph

    def run_workflow(self, state: dict):
        graph = self.build_workflow()
        return graph.ainvoke(state)
