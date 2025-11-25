from agents.workflow import SequentialWorkflowAgent
from agents.teacher_copilot import generate_weekly_plan
from agents.learner_profile import update_profile, segment_class
from agents.activity_generator import generate_activity
from agents.co_play import narrate
from agents.observation import process_observation
from agents.parent_coach import generate_mission
from agents.safety import check_safety

# Wrapper functions to adapt tools to Workflow steps (Context -> Result -> Context Update)

def step_planning(context):
    print("\n[Step 1] Teacher Planning")
    plan = generate_weekly_plan(context["theme"], context["goals"], "Mixed ability")
    return {"plan": plan}

def step_segmentation(context):
    print("\n[Step 2] Segmenting Class")
    # Setup mock data
    update_profile("Riya", "Math: Counting 1-5", "Strong")
    update_profile("Kabir", "Math: Counting 1-5", "Emerging")
    update_profile("Rohan", "Math: Counting 1-5", "Lagging")
    
    segments = segment_class("Math: Counting 1-5")
    return {"segments": segments}

def step_activity_generation(context):
    print("\n[Step 3] Generating Activities")
    activities = {}
    theme = context["theme"]
    for group, students in context["segments"].items():
        if not students: continue
        activity = generate_activity(theme, group, "Counting 1-5")
        
        # Safety Check
        safety_check = check_safety(activity)
        if safety_check["safe"]:
            activities[group] = activity
            print(f"Activity for {group}: {activity['title']}")
        else:
            print(f"Unsafe activity generated for {group}!")
    return {"activities": activities}

def step_coplay(context):
    print("\n[Step 4] Co-Play Narration")
    if "Lagging" in context["activities"]:
        act = context["activities"]["Lagging"]
        narrative = narrate(act["title"], act["description"], "intro")
        print(f"Narrator says: {narrative}")
    return {}

def step_observation(context):
    print("\n[Step 5] Observation & Update")
    obs_text = "Rohan counted 1-5 reliably today in the Feed the Lion game."
    observation = process_observation(obs_text)
    update_profile(observation["child_name"], observation["skill"], observation["status"], observation["evidence_summary"])
    return {"last_observation": observation}

def step_parent_coach(context):
    print("\n[Step 6] Parent Coach")
    from agents.learner_profile import get_profile
    child_name = context["last_observation"]["child_name"]
    profile = get_profile(child_name)
    mission = generate_mission(child_name, profile["skills"], context["theme"])
    print(f"Parent Mission for {child_name}: {mission}")
    return {"mission": mission}

def run_weekly_theme_flow(theme="Animals", goals=["Counting 1-5", "Social Skills"]):
    print(f"--- Starting Flow 1: Weekly Theme '{theme}' (SequentialWorkflow) ---")
    
    workflow = SequentialWorkflowAgent(
        name="WeeklyThemeWorkflow",
        steps=[
            step_planning,
            step_segmentation,
            step_activity_generation,
            step_coplay,
            step_observation,
            step_parent_coach
        ]
    )
    
    initial_context = {"theme": theme, "goals": goals}
    workflow.execute(initial_context)
    
    print("\n--- Flow 1 Complete ---")
