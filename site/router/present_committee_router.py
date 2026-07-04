from os.path import dirname, abspath, join
# app/routers/custom_router.py

from fastapi import APIRouter, Request, Path
from fastapi.templating import Jinja2Templates

from ..present_committee import PresentCommittee

THIS_FILE_PATH = abspath(__file__)
THIS_DIR_PATH = dirname(THIS_FILE_PATH)
PARENT_PATH = dirname(THIS_DIR_PATH)
TEMPLATE_PATH = join(PARENT_PATH, "templates")

print(TEMPLATE_PATH)

class PresentCommitteRouter(APIRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.templates = Jinja2Templates(directory=TEMPLATE_PATH)
        self.committee = PresentCommittee()

        self.add_api_route(
            "/current_committee", endpoint=self.show_committee, methods=["GET"]
        )
        self.add_api_route(
            "/committee/{position}", endpoint=self.show_committee_member, methods=["GET"]
        )

    async def show_committee_member(self, request: Request, position: str = Path()):
        
        return self.templates.TemplateResponse(
            request=request,
            name="committee_member.html",
            context= {
                "selected_member": self.committee.get_position_data(position)
            }
        )

    async def show_committee(self, request: Request):

        return self.templates.TemplateResponse(
            request=request,
            name="present_committee.html",
            context = {
                "all_members": self.committee.get_data()
            }
        )