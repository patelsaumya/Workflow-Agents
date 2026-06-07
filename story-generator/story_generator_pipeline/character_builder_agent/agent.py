from google.adk.agents import LlmAgent
from .prompt import CHARACTER_BUILDER_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

character_builder_agent = LlmAgent(
    name="CharacterBuilderAgent",
    model=os.getenv("MODEL"),
    instruction=CHARACTER_BUILDER_PROMPT,
    description="Builds main characters based on world + plot.",
    output_key="characters"
)