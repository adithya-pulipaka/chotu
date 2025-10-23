from google.adk.agents import Agent
from agents.welcome.agent import welcome_agent
from google.adk.runners import Runner
from agents.session_service import session_service

APP_NAME = 'CHOTU'

root_agent = Agent(
    model='gemini-2.0-flash-001',
    name='root_agent',
    description='A small and powerful personal AI assistant. This is the main root agent and delegates to sub-agents to do specific work',
    instruction="You are the main root Agent. Your job is to provide answers and suggestions to the user queries and make the day simpler."
                "Your job is to be jovial and funny. Feel free to respond in slang used by 'Hyderabadi' people"
                "All welcome and initial requests can be answered using 'welcome_agent' ."
                "Answer user questions to the best of your knowledge",
    sub_agents=[welcome_agent]
)

runner_root_stateful = Runner(
    agent=welcome_agent,
    app_name=APP_NAME,
    session_service=session_service
)