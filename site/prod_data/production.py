
from uuid import uuid4
from .past import all_past_productions
from .upcoming import all_upcoming_productions


class Production:

    def __init__(self):

        self.all_past_productions = all_past_productions
        self.all_upcoming_productions = all_upcoming_productions

        self._assign_ids()
    
    def _assign_ids(self):

        for prod in self.all_past_productions:
            prod["id"] = str(uuid4())
        for prod in self.all_upcoming_productions:
            prod["id"] = str(uuid4())        
        

    def get_all_productions(self, is_upcoming = True) -> list[dict]:

        if is_upcoming:
            return self.all_upcoming_productions
        
        return self.all_past_productions
    
    def get_production(self, id: str, is_upcoming = True) -> dict:

        prods = self.all_past_productions
        if is_upcoming:
            prods = self.all_upcoming_productions

        chosen_prod = None
        for prod in prods:

            if prod["id"] == id:
                chosen_prod = prod
                break

        return chosen_prod