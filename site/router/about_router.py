
from fastapi import Request, Path
from .router_base import BaseRouter

from ..present_committee import PresentCommittee

class AboutPageRouter(BaseRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.committee = PresentCommittee()
        self.add_api_route("/about", endpoint=self.about, methods=["GET"])
        self.add_api_route("/history", endpoint=self.history, methods=["GET"])
        self.add_api_route(
            "/present_committee", endpoint=self.show_committee, methods=["GET"]
        )
        self.add_api_route(
            "/committee/{position}", endpoint=self.show_committee_member, methods=["GET"]
        )

    async def about(self, request: Request):

        return self.templates.TemplateResponse(
            request= request,
            name="about.html",
            context={}
        )
    
    async def history(self, request:Request):

        return self.templates.TemplateResponse(
            request=request,
            name="history.html",
            context={}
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
