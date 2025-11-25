from agents.workflow import SequentialWorkflowAgent
from agents.learner_profile import update_profile, get_profile
from agents.activity_generator import generate_activity
from agents.observation import process_observation
from agents.parent_coach import generate_mission

def step_observation(context):
    print("\n[Step 1] Teacher Observation")
    obs_text = f"{context['child_name']} often grabs toys and struggles with turn-taking during free play."
    observation = process_observation(obs_text)
    update_profile(context['child_name'], observation["skill"], observation["status"], observation["evidence_summary"])
    return {"observation": observation}

def step_intervention(context):
    print("\n[Step 2] Generate Intervention")
    obs = context["observation"]
    activity = generate_activity("Social Skills", "Individual", obs["skill"])
    print(f"Suggested Activity: {activity['title']} - {activity['description']}")
    return {"activity": activity}

def step_parent_coach(context):
    print("\n[Step 3] Parent Coach")
    child_name = context["child_name"]
    profile = get_profile(child_name)
    mission = generate_mission(child_name, profile["skills"], "Sharing")
    print(f"Parent Mission: {mission}")
    return {"mission": mission}

def run_social_skills_flow(child_name="Sara"):
    print(f"--- Starting Flow 2: Social Skills Intervention for {child_name} (SequentialWorkflow) ---")
    
    workflow = SequentialWorkflowAgent(
        name="SocialSkillsWorkflow",
        steps=[
            step_observation,
            step_intervention,
            step_parent_coach
        ]
    )
    
    initial_context = {"child_name": child_name}
    workflow.execute(initial_context)
    
    print("\n--- Flow 2 Complete ---")
