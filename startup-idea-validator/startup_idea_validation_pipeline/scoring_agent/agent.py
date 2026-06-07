from google.adk.agents import LlmAgent
from .prompt import SCORING_AGENT_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

scoring_agent = LlmAgent(
    name="StartupScorer",
    model=os.getenv("MODEL"),
    instruction=SCORING_AGENT_PROMPT,
    output_key="score_result"
)