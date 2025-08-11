
from config.config import DEMO_TYPE
# from core.agents.retail.retail_assist import create_retail_agent
# from core.agents.telco.cymbal_assist import create_telco_agent
# from core.agents.gaming.gaming_assist import create_gaming_agent
# from core.agents.software.swe_agent import create_software_agent
from core.agents.simple.simple_assist import create_simple_agent
# from core.agents.campaign_designer.campaign_designer_assist import (
#     create_campaign_designer_agent,
# )

# from core.agents.data_science.agent import create_data_agent


# from core.agents.retail.context import RetailContext
# from core.agents.telco.context import TelcoContext
# from core.agents.gaming.context import GamingContext
from core.agents.simple.context import SimpleContext
# from core.agents.campaign_designer.context import CampaignDesignerContext
# from core.agents.data_science.context import DSAContext


from .logger import logger


def get_agent_config():
    agent_config = {"app_name": None, "root_agent": None, "context": None}

    if DEMO_TYPE == "simple":
        agent_config["app_name"] = "simple_assistant"
        agent_config["context"] = SimpleContext.CONTEXT
        agent_config["root_agent"] = create_simple_agent()

    elif DEMO_TYPE == "retail":
        agent_config["app_name"] = "cymbal_home_and_garden"
        agent_config["context"] = RetailContext.CUSTOMER_PROFILE
        agent_config["root_agent"] = create_retail_agent()

    elif DEMO_TYPE == "telco":
        agent_config["app_name"] = "cymbal_telco_assist"
        agent_config["context"] = TelcoContext.CUSTOMER_PROFILE
        agent_config["root_agent"] = create_telco_agent()

    elif DEMO_TYPE == "gaming":
        agent_config["app_name"] = "playstation_assist"
        agent_config["context"] = GamingContext.CUSTOMER_PROFILE
        agent_config["root_agent"] = create_gaming_agent()

    elif DEMO_TYPE == "software":
        agent_config["app_name"] = "swe_assist"
        agent_config["root_agent"] = create_software_agent()

    elif DEMO_TYPE == "campaign_designer":
        agent_config["app_name"] = "campaign_designer_assist"
        agent_config["context"] = CampaignDesignerContext.COMPANY_PROFILE
        agent_config["root_agent"] = create_campaign_designer_agent()

    elif DEMO_TYPE == "data_science":
        agent_config["app_name"] = "data_science_agent"
        agent_config["context"] = DSAContext.CONTEXT
        from core.agents.data_science.agent import root_agent as data_science_agent

        agent_config["root_agent"] = data_science_agent

    else:
        raise ValueError(f"Unknown DEMO_TYPE: `{DEMO_TYPE}`")

    return agent_config
