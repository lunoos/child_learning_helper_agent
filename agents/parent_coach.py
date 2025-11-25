from agents.base_agent import create_agent

def generate_mission(child_name: str, skills: dict, theme: str) -> str:
    """
    Generates a micro-mission for the parent based on child's skills and theme.
    """
    print(f"[ParentCoach] Generating mission for {child_name}")
    
    target_skill = "General Play"
    for skill, data in skills.items():
        if data["status"] in ["Lagging", "Emerging"]:
            target_skill = skill
            break
    
    if "Counting" in target_skill:
        return f"Mission: At dinner, ask {child_name} to count 3 spoons and 2 forks. Ask which pile has more!"
    
    if "Social" in target_skill:
        return f"Mission: Play a quick game of 'My Turn, Your Turn' with a toy car. Say '{child_name}'s turn!' clearly."

    return f"Mission: Ask {child_name} to draw a picture of a {theme} animal and tell you a story about it."

# Create the Agent instance
parent_coach_agent = create_agent(
    name="ParentCoachAgent",
    instruction="""
    You are the '5-Minute Coach'.
    Turn busy parents into effective co-educators.
    Use 'generate_mission' to create home activities.
    """,
    tools=[generate_mission]
)
