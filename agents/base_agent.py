try:
    from google.adk.agents.llm_agent import Agent
except ImportError:
    # Fallback for verification if strict import fails, 
    # but we aim for the correct one.
    from google.adk import Agent

def create_agent(name, instruction, tools=None, model="gemini-1.5-pro-001"):
    """
    Factory function to create an ADK Agent with standard configuration.
    """
    return Agent(
        name=name,
        model=model,
        instruction=instruction,
        tools=tools or []
    )
