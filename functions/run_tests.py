import asyncio
import os, time, pprint, subprocess, re
from dotenv import load_dotenv
from pathlib import Path
from .ValidationData.run_tests_function_validat import ProjectsInfo, RunTestsReturn
projects_path = Path(r"C:\Projects")

if not load_dotenv(Path(__file__).parent.parent.absolute() / ".env"):
    raise RuntimeError("Can't load env")
python_path_std = os.getenv("PYTHON_PATH")
a = os.listdir(projects_path)
pprint.pprint(a)

class RunTests():
    def __init__(self):
        self.projects:ProjectsInfo|None = None
    async def get_all_projects(self):
        self.projects = {
            "projects":os.listdir(projects_path),
            "last_check":time.time()
        }
        return self.projects

    async def _find_python_path(self, project_path:Path):
        dir_venv_name = next((dir_name for dir_name in os.listdir(project_path) if "venv" in dir_name), None)
        if dir_venv_name:
            python_path =  project_path / dir_venv_name  / "Scripts" / "python.exe"
            if not python_path.exists():
                raise TimeoutError
        else:
            python_path = Path(python_path_std)
        return python_path

    async def run_tests(self, project_name:str):
        project_run_path = projects_path / project_name
        if not project_run_path.exists():
            return RunTestsReturn(message="Project not exists").model_dump_json()
        dir_list = os.listdir(project_run_path)
        if "tests" not in dir_list and "test" not in dir_list:
            return RunTestsReturn(message="Project has not tests").model_dump_json()
        python_path = await self._find_python_path(project_path=project_run_path)
        process = await asyncio.create_subprocess_exec(python_path, "-m", "pytest", stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, cwd=project_run_path)
        stdout, stderr = await process.communicate()
        out = stdout.decode()
        err = stderr.decode()
        if len(err) > 1:
            return RunTestsReturn(message="Error!!", errored=err)
        result = RunTestsReturn(message="Successful run tests")
        passed_match = re.search(r"(\d+) passed", out)
        failed_match = re.search(r"(\d+) failed", out)

        passed = int(passed_match.group(1)) if passed_match else 0
        failed = int(failed_match.group(1)) if failed_match else 0
        result.success_tests = passed
        result.count_tests = passed + failed
        error_match = re.findall(r"FAILED test.+", out)
        result.errored = [str(i).strip() for i in error_match]
        return result