from os.path import dirname, abspath, join
# app/routers/custom_router.py

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

THIS_FILE_PATH = abspath(__file__)
THIS_DIR_PATH = dirname(THIS_FILE_PATH)
PARENT_PATH = dirname(THIS_DIR_PATH)

class ProductionRouter(APIRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.templates = Jinja2Templates(directory=join(PARENT_PATH, "templates"))

        self.add_api_route("/current-production", endpoint=self.home, methods=["GET", "POST"])

    async def home(self, request: Request):

        return self.templates.TemplateResponse(
            request= request,
            name="current_production.html",
            context={}
        )