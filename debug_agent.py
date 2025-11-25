from google.adk import Agent
try:
    agent = Agent(name="test", model="gemini-1.5-pro-001", system_instruction="test instruction")
    print("Success with system_instruction")
except Exception as e:
    print(f"Failed with system_instruction: {e}")

try:
    agent = Agent(name="test", model="gemini-1.5-pro-001")
    print("Success without system_instruction")
except Exception as e:
    print(f"Failed without system_instruction: {e}")
