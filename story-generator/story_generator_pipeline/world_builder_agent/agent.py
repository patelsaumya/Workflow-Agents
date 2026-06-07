from google.adk.agents import LlmAgent
from .prompt import WORLD_BUILDER_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

world_builder_agent = LlmAgent(
    name="WorldBuilderAgent",
    model=os.getenv("MODEL"),
    instruction=WORLD_BUILDER_PROMPT,
    description="Creates the fictional world.",
    output_key="world"
)