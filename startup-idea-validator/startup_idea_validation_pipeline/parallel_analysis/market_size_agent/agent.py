from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from .prompt import MARKET_SIZE_AGENT_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

market_size_agent = LlmAgent(
    name="MarketSizeResearcher",
    model=os.getenv("MODEL"),
    instruction=MARKET_SIZE_AGENT_PROMPT,
    tools=[google_search],
    output_key="market_size_data"
)