from agents.base_agent import create_agent
from utils import load_data, save_data

PROFILES_FILE = "learner_profiles.json"

def get_profile(child_name: str) -> dict:
    """
    Retrieves the learning profile for a specific child.
    """
    profiles = load_data(PROFILES_FILE)
    return profiles.get(child_name, {"name": child_name, "skills": {}})

def update_profile(child_name: str, skill: str, status: str, evidence: str = "") -> dict:
    """
    Updates the skill status for a child in their learning profile.
    Status should be one of: 'Strong', 'Emerging', 'Lagging'.
    """
    profiles = load_data(PROFILES_FILE)
    if child_name not in profiles:
        profiles[child_name] = {"name": child_name, "skills": {}}
    
    profiles[child_name]["skills"][skill] = {
        "status": status,
        "evidence": [evidence] if evidence else []
    }
    save_data(PROFILES_FILE, profiles)
    print(f"[LearnerProfile] Updated {child_name}: {skill} -> {status}")
    return profiles[child_name]

def segment_class(criteria_skill: str) -> dict:
    """
    Segments the class into groups (Strong, Emerging, Lagging) based on a specific skill.
    """
    profiles = load_data(PROFILES_FILE)
    segments = {"Strong": [], "Emerging": [], "Lagging": []}
    
    for name, data in profiles.items():
        skill_data = data["skills"].get(criteria_skill, {"status": "Lagging"})
        status = skill_data["status"]
        if status in segments:
            segments[status].append(name)
        else:
            segments["Lagging"].append(name)
    
    return segments

# Create the Agent instance
learner_profile_agent = create_agent(
    name="LearnerProfileAgent",
    instruction="""
    You are the 'Map-Maker' for a child learning system.
    Your goal is to build and maintain a dynamic learning map for each child.
    Use the provided tools to get, update, and analyze learner profiles.
    """,
    tools=[get_profile, update_profile, segment_class]
)
