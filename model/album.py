from dataclasses import dataclass

@dataclass
class Album:

	id:int
	title:str
	artist_id:str
	durata:int


	def __hash__(self):
	  return hash(self.id)

	def __eq__(self, other):
    	 return isinstance(other, Album) and self.id == other.id


