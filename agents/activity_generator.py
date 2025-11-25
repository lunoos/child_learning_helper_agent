from agents.base_agent import create_agent

def generate_activity(theme: str, target_group: str, skill_focus: str) -> dict:
    """
    Generates a personalized activity based on theme, target group, and skill focus.
    Returns a dictionary with title, description, materials, and duration.
    """
    print(f"[ActivityGenerator] Generating for {target_group} on {theme} ({skill_focus})")
    
    # Mock logic for MVP
    if theme == "Animals" and skill_focus == "Counting 1-5":
        if "Group C" in target_group or "Lagging" in target_group: 
            return {
                "title": "Feed the Lion",
                "description": "Put 1-3 paper fish into a lion box. Count aloud.",
                "materials": ["Cardboard box lion", "Paper fish"],
                "duration": "10 min"
            }
        elif "Group B" in target_group or "Emerging" in target_group: 
            return {
                "title": "Animal Train",
                "description": "Place 1-5 animals in the correct wagon order.",
                "materials": ["Toy animals", "Shoebox wagons"],
                "duration": "15 min"
            }
        else: # Strong
            return {
                "title": "Zoo Shop",
                "description": "Buy animal tickets using simple addition.",
                "materials": ["Tickets", "Play money"],
                "duration": "20 min"
            }
    
    if skill_focus == "Social: Turn-taking" or "Social" in skill_focus:
            return {
            "title": "Rolling Ball Circle",
            "description": "Sit in a circle. Roll the ball to a friend and say their name.",
            "materials": ["Soft ball"],
            "duration": "10 min"
        }

    return {
        "title": f"Generic {theme} Activity",
        "description": f"A fun activity about {theme} to practice {skill_focus}.",
        "materials": ["Basic classroom supplies"],
        "duration": "15 min"
    }

# Create the Agent instance
activity_generator_agent = create_agent(
    name="ActivityGeneratorAgent",
    instruction="""
    You are the 'Game Designer'.
    Turn learning needs into play-based, customized activities.
    Use 'generate_activity' to create activities.
    """,
    tools=[generate_activity]
)
