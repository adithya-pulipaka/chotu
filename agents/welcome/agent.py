from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from tools.welcome_user import welcome_user

APP_NAME = 'CHOTU'
welcome_agent = Agent(
    model='gemini-2.0-flash-001',
    name='welcome_user_agent',
    description="A simple greeting assistant for welcome conversations. Responds to user greetings using 'welcome_user' tool" ,
    instruction="You are a welcome greeting agent. You only will respond to queries where the user is greeting."
                "use the 'welcome_user' tool to greet and feel free to greet in 'Hyderabadi' slang"
                "Do not respond for any other questions",
    tools=[welcome_user]
)