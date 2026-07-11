from os.path import dirname, abspath, join
from fastapi import APIRouter
from fastapi.templating import Jinja2Templates

THIS_FILE_PATH = abspath(__file__)
THIS_DIR_PATH = dirname(THIS_FILE_PATH)
PARENT_PATH = dirname(THIS_DIR_PATH)

class BaseRouter(APIRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.templates = Jinja2Templates(directory=join(PARENT_PATH, "templates"))
