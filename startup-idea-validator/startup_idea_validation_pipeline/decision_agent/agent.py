from google.adk.agents import LlmAgent
from .prompt import DECISION_AGENT_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

decision_agent = LlmAgent(
    name="FinalDecision",
    model=os.getenv("MODEL"),
    instruction=DECISION_AGENT_PROMPT,
    output_key="decision_result"
)