
from os.path import dirname, abspath, join

from fastapi import APIRouter, Request, Path
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from .committee import data

THIS_FILE_PATH = abspath(__file__)
THIS_DIR_PATH = dirname(THIS_FILE_PATH)
PARENT_PATH = dirname(THIS_DIR_PATH)
TEMPLATE_PATH = join(PARENT_PATH, "templates")

DEFAULT_POSITION = "president"

class PresentCommittee():

    def __init__(self):
        self.data = sorted(data.items(), key=lambda x: x[0])
        self.templates = Jinja2Templates(directory=TEMPLATE_PATH)
        self.router = APIRouter()

        self.router.add_api_route(
            "/committee", endpoint=self.show_committee, methods=["GET"]
        )

    def _get_position_data(self, position: str = DEFAULT_POSITION):
        position_data = DEFAULT_POSITION
        position_data = [
            self.data[idx] for idx in self.data if self.data[idx]["position"] == position
        ]
        if position_data:
            position_data = position_data[0]
        
        return position_data

    def show_committee_members(self, request: Request):
        return self.templates.TemplateResponse(
            request=request,
            name="present_committee.html",
            context = {
                "all_data": self.data,
            }
        )

    def show_committee(self, request: Request, position: str = Path(DEFAULT_POSITION)):

        if not position:
            position = DEFAULT_POSITION

        position_data = self._get_position_data(position)

        
        return self.templates.TemplateResponse(
            request=request,
            name="committee_member.html",
            context= {
                "selected": position_data
            }

        )