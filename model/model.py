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

     self.id_map = {a.id: a for a in self.nodi}

     self.G.add_nodes_from(self.nodi)


     archi=DAO.archi()


     if archi is None:
         return False

     for a1,a2 in archi:

         if a1 in self.id_map and a2 in self.id_map:
             self.G.add_edge(self.id_map[a1],self.id_map[a2])

     return True



    def get_nodi_ordinati(self):

         return sorted(self.G.nodes, key=lambda n: n.title)




    def dimensione_componente(self,a1):


         componente=nx.node_connected_component(self.G,a1)

         return len(componente), sum(a.durata for a in componente)


    def get_num_nodi(self):

        return self.G.number_of_nodes()



    def get_num_archi(self):
        return self.G.number_of_edges()


    def get_nodo(self, id_album):
        return self.id_map.get(id_album)
























































