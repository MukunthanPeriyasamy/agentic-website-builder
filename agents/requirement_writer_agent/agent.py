from google.adk.agents import LlmAgent
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..','..')))
from utils.file_loader import load_file_content

requirement_writer_agent =LlmAgent(
    model = 'gemini-2.5-flash',
    name = 'requirement_writer_agent',
    description = load_file_content('agents/requirement_writer_agent/descriptions.txt'),
    instruction = load_file_content('agents/requirement_writer_agent/instructions.txt'),
    output_key='requirement_writer_agent_output'
)
