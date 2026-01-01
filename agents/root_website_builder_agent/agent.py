from google.adk.agents import SequentialAgent
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..','..')))
from utils.file_loader import load_file_content
from agents.requirement_writer_agent.agent import requirement_writer_agent
from agents.designer_agent.agent import designer_agent
from agents.code_writer_agent.agent import code_writer_agent

root_agent = SequentialAgent(
    name='root_website_builder_agent',
    description=load_file_content('agents/root_website_builder_agent/description.txt'),
    sub_agents=[
        requirement_writer_agent,
        designer_agent,
        code_writer_agent
    ]
)