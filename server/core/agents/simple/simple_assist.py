from typing import Any, List, Dict
from google.adk.agents import Agent
from google.adk.tools import BaseTool

from google.adk.agents.invocation_context import InvocationContext
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest
from google.adk.models.llm_response import LlmResponse

from config.config import MODEL
# from .sales_specialist import create_sales_agent
from .prompts import Prompts
from ...session_utils import SessionUtils
from ...logger import logger

from .tools import (
    example_tool
)

# Add Callbacks Methods Here

# This is currently noop because Model / Agent callbacks aren't working in
# Streaming run_live implementation
def before_model_example_callback(context: InvocationContext, request: LlmRequest) -> LlmResponse:
    logger.debug("Inside before model callback")

def before_tool_example_callback(tool: BaseTool, args: Dict[str, Any], context: CallbackContext):
    logger.debug("Inside before tool callback")
    logger.debug(f"tool name:{tool.name}, args:{args}")

# END Callbacks

def create_simple_agent(
        model: Any = MODEL,
        name: str = "simple_agent",
        greeting_prompt: str = "",
        global_instructions: str = Prompts.GLOBAL_PROMPT,
        instruction: str = Prompts.INSTRUCTION_PROMPT, 
        flow: str = "auto",
        tools: List[BaseTool] = [],
        sub_agents: List[Agent] = []
        ) -> Agent:
    
    """Factory method to create a configured CymbalTelcoAgent instance."""
    default_tools = [example_tool]
    
    # Currently multi agent isn't implemented in run_live
    # this is WIP, so we cannot use child agent.
    # default_sub_agents = [create_sales_agent()]
    default_sub_agents = []
    
    # dedupe any tools
    final_tools = SessionUtils.dedupe_lists(default_tools, tools)
        
    # dedupe any child agents
    final_sub_agents = SessionUtils.dedupe_lists(default_sub_agents, sub_agents)

    agent = Agent(
            model=model,
            name=name,
            description="",
            global_instruction=global_instructions,
            instruction=instruction,
            tools=final_tools,)
            #sub_agents=final_sub_agents,)
    
    # add callbacks to agent object here before returning Agent
    # agent.before_tool_callback = before_tool_example_callback
    # agent.after_tool_callback = None

    # agent.before_agent_callback = None
    # agent.after_agent_callback = None

    # agent.before_model_callback = before_model_example_callback
    # agent.after_model_callback = None

    return agent