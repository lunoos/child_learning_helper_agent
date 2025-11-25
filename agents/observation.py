from agents.base_agent import create_agent

def process_observation(text_input: str) -> dict:
    """
    Processes a raw text observation and extracts structured data.
    Returns a dictionary with child_name, skill, status, and evidence_summary.
    """
    print(f"[Observation] Processing: {text_input}")
    
    # Simple rule-based extraction for MVP/Demo purposes
    lower_input = text_input.lower()
    
    result = {
        "child_name": "Unknown",
        "skill": "General",
        "status": "Emerging",
        "evidence_summary": text_input
    }
    
    if "riya" in lower_input:
        result["child_name"] = "Riya"
    elif "kabir" in lower_input:
        result["child_name"] = "Kabir"
    elif "sara" in lower_input:
        result["child_name"] = "Sara"
    elif "rohan" in lower_input:
        result["child_name"] = "Rohan"
        
    if "wrote 'r'" in lower_input:
        result["skill"] = "Letter Formation (R)"
        result["status"] = "Strong"
    elif "reverses 's'" in lower_input:
        result["skill"] = "Letter Formation (S)"
        result["status"] = "Emerging"
    elif "turn-taking" in lower_input:
        result["skill"] = "Social: Turn-taking"
        result["status"] = "Lagging" if "struggle" in lower_input or "grabs" in lower_input else "Emerging"
    elif "1-5" in lower_input:
            result["skill"] = "Math: Counting 1-5"
            result["status"] = "Strong" if "reliably" in lower_input else "Emerging"

    return result

# Create the Agent instance
observation_agent = create_agent(
    name="ObservationAgent",
    instruction="""
    You are the 'Notetaker' for a child learning system.
    Your goal is to convert messy, manual observations into structured, usable data.
    Use the 'process_observation' tool to analyze text inputs.
    """,
    tools=[process_observation]
)
