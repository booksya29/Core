from functions.run_tests import RunTests, ProjectsInfo, RunTestsReturn
from pathlib import Path
import pytest, time

@pytest.mark.asyncio
async def test_get_all_projects():
    result:ProjectsInfo = await RunTests().get_all_projects()
    assert "Core" in result["projects"] and time.time() - result["last_check"] < 20



@pytest.mark.asyncio
@pytest.mark.parametrize("project_name, result_msg", [("not_exist_project", "Project not exists"), ("Lab5", "Project has not tests")])
async def test_run_tests(project_name, result_msg):
    result:dict = await RunTests().run_tests(project_name)
    result:RunTestsReturn = RunTestsReturn.model_validate_json(result)
    assert result.message == result_msg


@pytest.mark.parametrize("project_path, excepted_venv_path", [
    (Path(r"C:\Projects\BobSnailParser-main"), Path('C:\\Apps\\anaconda3\\python.exe')),
    ((Path(r"C:\Projects\Lab5")), Path('C:\\Projects\\Lab5\\.venv\\Scripts\\python.exe'))
])
@pytest.mark.asyncio
async def test_find_python_path(project_path, excepted_venv_path):
    result = (await RunTests()._find_python_path(project_path))
    assert result == excepted_venv_path

@pytest.mark.asyncio
async def test_run_tests():
    result = (await RunTests().run_tests("ApiShop"))
    print(result)