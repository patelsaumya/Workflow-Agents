from google.adk.agents import SequentialAgent
from .parallel_analysis.agent import parallel_analysis
from .scoring_agent.agent import scoring_agent
from .decision_agent.agent import decision_agent

startup_pipeline = SequentialAgent(
    name="StartupIdeaEvaluator",
    sub_agents=[
        parallel_analysis,
        scoring_agent,
        decision_agent
    ]
)

root_agent = startup_pipeline