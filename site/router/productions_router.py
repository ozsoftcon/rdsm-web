
from fastapi import Request, Path
from .router_base import BaseRouter

from ..prod_data import Production

class ProductionRouter(BaseRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.productions = Production()
        self.add_api_route("/upcoming/all", endpoint=self.upcoming_list, methods=["GET"])
        self.add_api_route("/past/all", endpoint=self.past_list, methods=["GET"])
        self.add_api_route("/upcoming/prod/{id}", endpoint=self.show_upcoming, methods=["GET"])
        self.add_api_route("/past/prod/{id}", endpoint=self.show_past, methods=["GET"])

    async def upcoming_list(self, request: Request):

        prods = self.productions.get_all_productions(is_upcoming=True)
        return self.templates.TemplateResponse(
            request= request,
            name="upcoming.html",
            context={
                "prods": prods
            }
        )
    
    async def past_list(self, request: Request):
        
        prods = self.productions.get_all_productions(is_upcoming=False)
        return self.templates.TemplateResponse(
            request= request,
            name="past.html",
            context={
                "prods": prods
            }
        )
    
    async def show_upcoming(self, request:Request, id: str = Path()):

        prod = self.productions.get_production(id, is_upcoming=True)
        return self.templates.TemplateResponse(
            request=request,
            name="upcoming_prod.html",
            context={
                "prod": prod
            }
        )
    
    
    async def show_past(self, request: Request, id: str = Path()):

        prod = self.productions.get_production(id, is_upcoming=False)
        return self.templates.TemplateResponse(
            request=request,
            name="past_prod.html",
            context= {
                "prod": prod
            }
        )