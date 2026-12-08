import pytest

from app.config import get_settings
from app.workspace import read_file, list_project_files


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    (tmp_path / "helpers").mkdir()
    (tmp_path / "test_a.py").write_text("def test_a():\n    assert True\n")
    (tmp_path / "helpers" / "data.py").write_text("X = 1\n")
    monkeypatch.setattr(get_settings(), "workspace_dir", tmp_path)
    (tmp_path / "empty").mkdir()
    return tmp_path


@pytest.mark.parametrize(
    ["file_path", "expected"], [
        ("../.env", "Access denied"),
        ("nonexistent.py", "nonexistent.py does not exist."),
        ("helpers", "helpers is not a valid file."),
        ("/etc/passwd", "Access denied"),
        ("helpers/../../.env", "Access denied"),
    ],
)
def test_read_file_handles_invalid_paths(workspace, file_path, expected):
    result = read_file.invoke({"file_path": file_path})
    assert result.startswith(expected)


def test_read_file_returns_content(workspace):
    result = read_file.invoke({"file_path": "test_a.py"})

    assert "def test_a" in result


def test_list_project_files_finds_files_recursively(workspace):
    result = list_project_files.invoke({"directory": "."})

    assert result == "helpers/data.py\ntest_a.py"


def test_list_project_files_subdirectory(workspace):
    result = list_project_files.invoke({"directory": "helpers"})

    assert result == "helpers/data.py"


def test_list_project_files_blocks_outside_dir(workspace):
    result = list_project_files.invoke({"directory": "../"})
    assert result.startswith("Access denied")


def test_list_project_files_empty_dir(workspace):
    result = list_project_files.invoke({"directory": "empty"})
    assert result == "No Python files found."
