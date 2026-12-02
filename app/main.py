from langchain.agents import create_agent

from app.llm import get_llm
from app.workspace import read_file, list_project_files

SYSTEM_PROMPT = """
You are an expert QA Automation Engineer.

You can inspect Python projects using your tools.

When users ask about project files,
use the available tools when necessary.

Explain your findings clearly.
"""


def build_agent():
    return create_agent(
        model=get_llm(),
        tools=[read_file, list_project_files],
        system_prompt=SYSTEM_PROMPT,
    )


if __name__ == "__main__":
    agent = build_agent()

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": "List all Python files in my project."}
        ]
    })

    print(response["messages"][-1].content)
