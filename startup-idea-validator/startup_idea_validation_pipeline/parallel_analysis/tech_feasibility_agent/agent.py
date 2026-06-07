from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from .prompt import TECH_FEASIBILITY_AGENT_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

tech_feasibility_agent = LlmAgent(
    name="TechFeasibility",
    model=os.getenv("MODEL"),
    instruction=TECH_FEASIBILITY_AGENT_PROMPT,
    tools=[google_search],
    output_key="tech_feasibility"
)