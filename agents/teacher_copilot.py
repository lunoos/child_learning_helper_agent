from agents.base_agent import create_agent

def generate_weekly_plan(theme: str, goals: list, class_profile_summary: str) -> dict:
    """
    Generates a weekly plan based on theme and goals.
    """
    print(f"[TeacherCopilot] Generating plan for '{theme}'")
    
    return {
        "theme": theme,
        "goals": goals,
        "whole_class_activities": [
            "Circle Time Story: The Lost Puppy",
            "Music & Movement: Animal Dance"
        ],
        "centers": {
            "Math Center": "Feed the Lion (Counting)",
            "Art Center": "Animal Masks",
            "Sensory Bin": "Find the Hidden Animals"
        },
        "notes": "Focus on Riya and Kabir for social interactions this week."
    }

# Create the Agent instance
teacher_copilot_agent = create_agent(
    name="TeacherCopilotAgent",
    instruction="""
    You are the 'Planner'.
    Save teacher time on planning and documentation.
    Use 'generate_weekly_plan' to create curriculum.
    """,
    tools=[generate_weekly_plan]
)
