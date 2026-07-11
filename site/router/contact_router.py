
from fastapi import Request
from .router_base import BaseRouter

from ..present_committee import PresentCommittee

class ContactRouter(BaseRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.committee = PresentCommittee()
        self.add_api_route("/contact", endpoint=self.contact, methods=["GET"])
    
    def contact(self, request: Request):

        return self.templates.TemplateResponse(
            request=request,
            name="contact.html",
            context={}
        )