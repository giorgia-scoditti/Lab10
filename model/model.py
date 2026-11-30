from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._dizionario_nodes = {}
        self._edges = None
        self._dizionario_edges = {}
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        nodi = self.get_all_nodes()
        for n in nodi:
            self.G.add_node(n)

        archi = self.get_all_edges()
        for u, v, peso in archi:
            if peso >= threshold:
                self.G.add_edge(u, v, peso = peso)

    def get_all_nodes(self):
        if self._nodes is None:
            self._nodes = DAO.read_all_filiali()
        for filiale in self._nodes:
            self._dizionario_nodes[filiale.id] = filiale
        return self._nodes

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        nodi = DAO.read_all_filiali()
        numero_nodi = len(nodi)
        return numero_nodi

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        if self._edges is None:
            self._edges = DAO.read_all_collegamenti()
        for bonifico in self._edges:
            self._dizionario_edges[bonifico.id] = bonifico

        archi = {}
        for bonifico in self._edges:
            u = bonifico.id_filiale_origine
            v = bonifico.id_filiale_destinazione

            coppia = min(u, v), max(u, v)
            if coppia not in archi:
                archi[coppia] = []
            archi[coppia].append(bonifico.importo)

        result = []
        for coppia, importi in archi.items():
            u = self._dizionario_nodes[coppia[0]]
            v = self._dizionario_nodes[coppia[1]]

            peso = sum(importi) / len(importi)
            result.append((u, v, peso))
        return result