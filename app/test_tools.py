from app.tools import list_projects_files

result = list_projects_files.invoke({"directory": "tests"})

print(result)