from google.adk.agents import LlmAgent
from .prompt import PLOT_DESIGNER_PROMPT
from dotenv import load_dotenv
import os
load_dotenv()

plot_designer_agent = LlmAgent(
    name="PlotDesignerAgent",
    model=os.getenv("MODEL"),
    instruction=PLOT_DESIGNER_PROMPT,
    description="Designs the plot outline.",
    output_key="plot_outline"
)