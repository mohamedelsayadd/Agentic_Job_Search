from src.workflow.graph import build_workflow


class Workflow:
    def __init__(self):
        self.graph = build_workflow()

    def run(self, input_data):
        return self.graph.invoke(input_data)
