
from os.path import dirname, abspath, join

from .data import data

DEFAULT_POSITION = "president"

class PresentCommittee():

    def __init__(self):
        self.data = sorted(data.items(), key=lambda x: x[0])
        
    def get_data(self):

        return [
            data[1] for data in self.data
        ]
    
    def get_position_data(self, position: str = DEFAULT_POSITION):
        position_data = DEFAULT_POSITION
        position_data = [
            data[1] for data in self.data if data[1]["position"] == position
        ]
        if position_data:
            position_data = position_data[0]
        
        return position_data

   