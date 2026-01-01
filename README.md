# Google ADK Learning Project: Automated Website Builder

This project is a fundamental exploration of the **Google Agent Development Kit (ADK)**. It serves as a practical example to learn how to build, orchestrate, and deploy AI agents.

The core objective is to demonstrate a **Sequential Agent Workflow** where multiple specialized agents collaborate to build a complete, single-file HTML website from a simple user prompt.

## Project Overview

This is an end-to-end multi-agent system that simulates a real-world software development lifecycle:

1.  **Requirement Analysis**: Understanding what to build.
2.  **System Design**: Planning the visuals and architecture.
3.  **Implementation**: Writing the code and saving the artifact.

## Prerequisites

- **Python 3.10+**
- **uv**: This project uses `uv` for fast, reliable dependency and environment management. (No Conda or Pip required).
- **Google ADK**: Check [Google ADK Documentation](https://github.com/google/adk) for API keys and setup.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <your-repo-url>
    cd google-adk-learning
    ```

2.  **Set up the environment with `uv`:**

    ```bash
    uv venv
    uv pip install -r requirements.txt
    ```

    _(Note: Ensure you have `google-adk` installed)_

3.  **Configure Environment Variables:**
    Create a `.env` file in the root directory and add your necessary API keys (e.g., Gemini API key).

## Usage

To start the agent system, use the ADK CLI:

```bash
adk web agents
```

Once the server is running, you can interact with the **`root_website_builder_agent`**.

**Example Prompt:**

> "Build me a modern, dark-themed portfolio website for a photographer named Leo. I want a gallery grid, an about section, and a contact form."

## Architecture & Walkthrough

The project uses a **Sequential Agent** (`root_website_builder_agent`) to chain three specialized **LLM Agents**:

### 1. Requirement Writer Agent (`agents/requirement_writer_agent`)

- **Role**: Product Manager / Business Analyst.
- **Input**: User's raw text prompt.
- **Action**: Analyzing the request, asking clarifying questions (simulated), and structuring a detailed **Requirements Document**.
- **Output**: A Markdown-formatted scope of work.

### 2. Designer Agent (`agents/designer_agent`)

- **Role**: UI/UX Designer.
- **Input**: The Requirements Document from the previous step.
- **Action**: Translating requirements into a **Design Blueprint**. It defines:
  - **Design Tokens**: Color palettes (Hex codes), Typography scales.
  - **Components**: Visual specs for buttons, cards, navbars.
  - **Layout**: CSS Grid/Flexbox structures.
- **Output**: A text-based "Figma file" / Specification.

### 3. Code Writer Agent (`agents/code_writer_agent`)

- **Role**: Senior Frontend Developer.
- **Input**: The Design Blueprint + Requirements Document.
- **Action**: Writing the actual HTML, CSS, and JavaScript.
- **Tool Usage**: It uses a custom tool `write_to_html_file` (located in `tools/file_writer.py`) to save the final code.
- **Output**: A fully functional `.html` file saved in the `outputs/` directory.

---

### Key Concepts Learned

- **Agent Chains**: How to pass context (outputs) from one agent to the next.
- **Tool Creation**: How to give agents capability to interact with the file system (`file_writer.py`).
- **Prompt Engineering**: Structuring `instructions.txt` and `descriptions.txt` to define specialized personas.
- **Context Management**: Handling imports and paths within a multi-module Python project.
