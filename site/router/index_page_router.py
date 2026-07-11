
from fastapi import Request
from .router_base import BaseRouter

class IndexPageRouter(BaseRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.add_api_route("/", endpoint=self.home, methods=["GET", "POST"])

    async def home(self, request: Request):

        return self.templates.TemplateResponse(
            request= request,
            name="index.html",
            context={}
        )