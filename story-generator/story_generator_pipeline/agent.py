from google.adk.agents import SequentialAgent
from .world_builder_agent.agent import world_builder_agent
from .plot_designer_agent.agent import plot_designer_agent
from .character_builder_agent.agent import character_builder_agent
from .story_writer_agent.agent import story_writer_agent
from .editor_agent.agent import editor_agent

story_pipeline_agent = SequentialAgent(
    name="StoryPipelineAgent",
    sub_agents=[
        world_builder_agent,
        plot_designer_agent,
        character_builder_agent,
        story_writer_agent,
        editor_agent
    ],
    description="Generates a complete story: world → plot → characters → draft → polished story."
)

root_agent = story_pipeline_agent