
from uuid import uuid4

winners = [
    {
        "year": "2020",
        "name": "Winner 1",
        "id": str(uuid4())
    },
    {
        "year": "2019",
        "name": "Winner 2",
        "id": str(uuid4())
    },

]

class Winner:

    def __init__(self):

        self.winner_data = winners

    def get_all_winners(self):

        return self.winner_data
    
    def get_winner(self, winnder_id: str) -> dict:

        selected_winner = [
            winner for winner in self.winner_data if winner["id"] == winnder_id
        ]
        if selected_winner:
            return selected_winner[0]
        return None