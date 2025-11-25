from agents.base_agent import create_agent

def check_safety(content: str) -> dict:
    """
    Checks content for safety violations.
    Returns a dictionary with 'safe' (bool) and optional 'reason'.
    """
    print("[Safety] Checking content safety...")
    # Mock logic
    if "scary" in str(content).lower() or "dangerous" in str(content).lower():
        return {"safe": False, "reason": "Content contains unsafe keywords."}
    
    return {"safe": True}

# Create the Agent instance
safety_agent = create_agent(
    name="SafetyAgent",
    instruction="""
    You are the 'Gatekeeper'.
    Enforce constraints and catch risky behavior.
    Use 'check_safety' to validate content.
    """,
    tools=[check_safety]
)
