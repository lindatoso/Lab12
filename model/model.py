import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self._lista_magazzini = []
        self._dict_magazzini = {}

        self._pesi = []

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        rotte = DAO.read_rotte_per_year(year)
        self.get_all_magazzini()

        for r in rotte:
            if r.tipo_strada == 'statale':
                fattore = 1.5
            elif r.tipo_strada == 'sterrata':
                fattore = 2
            else:
                fattore = 1

            u = self._dict_magazzini[r.id_magazzino1]
            v = self._dict_magazzini[r.id_magazzino2]
            peso = float(r.distanza) * fattore
            self._pesi.append(peso)

            self.G.add_edge(u, v, peso = peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        p_min = min(self._pesi)
        p_max = max(self._pesi)

        return p_min, p_max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        list_greater = []
        list_lesser = []

        for edge in list(self.G.edges):
            if self.G.edges[edge]['peso'] > soglia:
                list_greater.append(edge)
            else:
                list_lesser.append(edge)

        return len(list_lesser), len(list_greater)

    def get_all_magazzini(self):

        self._lista_magazzini = DAO.read_all_magazzini()
        for m in self._lista_magazzini:
            self._dict_magazzini[m.id] = m

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    def get_cammino_minimo(self, soglia):

        G_filtrato = nx.subgraph_view(self.G, filter_edge = lambda u, v : self.G.edges[u,v]['peso']> soglia)
        cammino = nx.shortest_path(G_filtrato, weight = 'peso')
        if len(list(cammino)) >=2:
            return list(cammino)
        else:
            return None