from agents.base_agent import create_agent

def narrate(activity_title: str, activity_description: str, action: str = "intro") -> str:
    """
    Generates narration for a game state.
    Action can be 'intro' or 'prompt'.
    """
    print(f"[CoPlay] Narrating {action} for {activity_title}")
    
    if action == "intro":
        return f"Hello friends! Today we are going to play {activity_title}. {activity_description} Let's get started!"
    
    if action == "prompt":
        return "Can you find the red lion? What does the lion say?"
        
    return "Great job everyone!"

# Create the Agent instance
co_play_agent = create_agent(
    name="CoPlayAgent",
    instruction="""
    You are the 'Story Guide'.
    Be a voice / narration layer that supports activities.
    Use 'narrate' to generate speech.
    """,
    tools=[narrate]
)
