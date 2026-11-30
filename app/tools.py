
from pathlib import Path
from langchain.tools import tool

# Directorio permitido para nuestro agente
PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = PROJECT_ROOT / "workspace"


@tool
def read_file(file_path: str) -> str:
    """
    Read the content of a file inside the workspace.
    """

    path = (WORKSPACE / file_path).resolve()

    # Security: prevent access outside workspace
    if not path.is_relative_to(WORKSPACE):
        return "Access denied: file is outside workspace."

    if not path.exists():
        return f"{file_path} does not exist."

    if not path.is_file():
        return f"{file_path} is not a valid file."

    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return "Error: file is not a valid UTF-8 text file."
    except OSError as error:
        return f"Error reading file: {error}"


@tool
def list_project_files(directory: str = ".") -> str:
    """
    List all Python files inside a project directory,
    including files in subdirectories.
    """

    path = (WORKSPACE / directory).resolve()

    # Security validation
    if not path.is_relative_to(WORKSPACE):
        return "Access denied: directory is outside workspace."

    if not path.exists():
        return f"{directory} does not exist."

    if not path.is_dir():
        return f"{directory} is not a valid directory."

    files = sorted(path.rglob("*.py"))

    if not files:
        return "No Python files found."

    return "\n".join(
        str(file.relative_to(WORKSPACE))
        for file in files
        if file.is_file()
    )
