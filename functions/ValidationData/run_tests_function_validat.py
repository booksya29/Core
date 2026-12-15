from typing import TypedDict
from pydantic import BaseModel
class ProjectsInfo(TypedDict):
    projects:list
    last_check:float


class RunTestsReturn(BaseModel):
    message:str
    success_tests:int = 0
    count_tests:int = 0
    errored:str|None = None