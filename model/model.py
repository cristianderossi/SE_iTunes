import networkx as nx

from database.dao import DAO


class Model:
    def __init__(self):
        self.G=nx.Graph()
        self.nodi=[]
        self.id_map={}
        self.best=[]
        self.peso=-1




    def crea_grafo(self,d):

     if self.G is None:
        self.G=nx.Graph()

     self.G.clear()

     self.nodi=DAO.minuti(d)

     if self.nodi is None:
         return False





























