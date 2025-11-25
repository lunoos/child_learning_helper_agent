import argparse
from flows.weekly_theme_flow import run_weekly_theme_flow
from flows.social_skills_flow import run_social_skills_flow

def main():
    parser = argparse.ArgumentParser(description="Child Learning Helper Agent CLI")
    parser.add_argument("--flow", choices=["weekly_theme", "social_skills"], required=True, help="The flow to run")
    
    args = parser.parse_args()
    
    if args.flow == "weekly_theme":
        run_weekly_theme_flow()
    elif args.flow == "social_skills":
        run_social_skills_flow()

if __name__ == "__main__":
    main()
