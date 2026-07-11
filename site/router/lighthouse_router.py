
from fastapi import Request, Path

from ..lighthouse import Winner
from .router_base import BaseRouter


class LightHouseRouter(BaseRouter):

    def __init__(
        self
    ):
        
        super().__init__()
        self.winner = Winner()
        self.add_api_route("/lighthouse", endpoint=self.lighthouse, methods=["GET"])
        self.add_api_route("/lighthouse/winners", endpoint=self.winner_list, methods=["GET"])
        self.add_api_route("/lighthouse/winner/{id}", endpoint=self.winner_info, methods=["GET"])
        self.add_api_route("/lighthouse/rules", endpoint=self.rules, methods=["GET"])
        
    async def lighthouse(self, request: Request):

        return self.templates.TemplateResponse(
            request= request,
            name="lighthouse.html",
            context={}
        )
    
    async def winner_list(self, request: Request):

        all_winners = self.winner.get_all_winners()
        return self.templates.TemplateResponse(
            request=request,
            name="lighthouse_winners.html",
            context = {
                "winners": all_winners
            }
        )
    
    async def winner_info(self, request: Request, id: str = Path()):

        winner = self.winner.get_winner(id)
        return self.templates.TemplateResponse(
            request=request,
            name="lighthouse_winner.html",
            context = {
                "winner": winner
            }
        )
    
    async def rules(self, request: Request):

        return self.templates.TemplateResponse(
            request=request,
            name="lighthouse_rules.html",
            context={}
        )