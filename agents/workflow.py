from google.adk.agents.llm_agent import Agent
from typing import Any, List

class SequentialWorkflowAgent(Agent):
    """
    A custom agent that executes a sequence of steps (agents or functions) in order.
    This mimics the behavior of a SequentialAgent if it were available in ADK.
    """
    steps: List[Any] = []

    def __init__(self, name, steps, model="gemini-1.5-pro-001"):
        super().__init__(name=name, model=model)
        self.steps = steps

    def execute(self, initial_context=None):
        context = initial_context or {}
        self.log(f"Starting sequential workflow with {len(self.steps)} steps.")
        
        for step in self.steps:
            self.log(f"Executing step: {step.__name__ if hasattr(step, '__name__') else step.name}")
            
            if hasattr(step, 'execute'): # It's an Agent
                # Assuming agents take context and return updated context or result
                # For ADK Agent, we might need to invoke it differently.
                # For this custom implementation, we'll assume a standard interface we define.
                result = step.execute(context) 
            elif callable(step): # It's a function tool
                # Pass context as kwargs if the function accepts them, or just call it
                import inspect
                sig = inspect.signature(step)
                if 'context' in sig.parameters:
                    result = step(context)
                else:
                    kwargs = {k: context[k] for k in sig.parameters if k in context}
                    result = step(**kwargs)
            else:
                self.log(f"Unknown step type: {type(step)}")
                continue

            if isinstance(result, dict):
                context.update(result)
            
        self.log("Workflow complete.")
        return context

    def log(self, message):
        print(f"[{self.name}] {message}")
