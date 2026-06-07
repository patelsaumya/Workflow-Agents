from google.adk.agents import LlmAgent
from .prompt import EDITOR_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

editor_agent = LlmAgent(
    name="EditorAgent",
    model=os.getenv("MODEL"),
    instruction=EDITOR_PROMPT,
    description="Edits and improves the draft story.",
    output_key="final_story"
)
