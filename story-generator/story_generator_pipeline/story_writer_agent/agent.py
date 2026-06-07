from google.adk.agents import LlmAgent
from .prompt import STORY_WRITER_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

story_writer_agent = LlmAgent(
    name="StoryWriterAgent",
    model=os.getenv("MODEL"),
    instruction=STORY_WRITER_PROMPT,
    description="Writes the story based on world, plot, and characters.",
    output_key="story_draft"
)
