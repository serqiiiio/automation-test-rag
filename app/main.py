from dotenv import load_dotenv
from langchain.agents import  create_agent

from app.tools import read_file, list_project_files

load_dotenv()

agent = create_agent(
    model="claude-sonnet-4-6",
    tools=[read_file, list_project_files],
    system_prompt="""
    You are an expert QA Automation Engineer.

    You can inspect Python projects using your tools.

    When users ask about project files,
    use the available tools when necessary.

    Explain your findings clearly.
    """
)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "List all Python files in my project."
        }
    ]
})

print(response["messages"][-1].content)