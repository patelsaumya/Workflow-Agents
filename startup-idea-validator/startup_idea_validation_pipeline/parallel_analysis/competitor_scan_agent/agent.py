from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from .prompt import COMPETITOR_SCAN_AGENT_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()


competitor_scan_agent = LlmAgent(
    name="CompetitorScan",
    model=os.getenv("MODEL"),
    instruction=COMPETITOR_SCAN_AGENT_PROMPT,
    tools=[google_search],
    output_key="competitor_list"
)