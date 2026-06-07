from google.adk.agents import ParallelAgent
from .market_size_agent.agent import market_size_agent
from .competitor_scan_agent.agent import competitor_scan_agent
from .tech_feasibility_agent.agent import tech_feasibility_agent

parallel_analysis = ParallelAgent(
    name="ParallelStartupResearch",
    sub_agents=[market_size_agent, competitor_scan_agent, tech_feasibility_agent]
)
