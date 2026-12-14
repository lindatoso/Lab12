import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()

        # inizializzo lista e dizionario per contenere i magazzini
        self._lista_magazzini = []
        self._dict_magazzini = {}

        # lista per raccogliere i pesi degli archi del grafo
        self._pesi = []

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO

        # pulisco i contenuti del grafo
        self.G.clear()

        # calcolo le rotte richiamando funzione DAO e passando l'anno
        rotte = DAO.read_rotte_per_year(year)

        # richiamo funzione per ottenere tutti i magazzini
        self.get_all_magazzini()

        # per ogni rotta
        for r in rotte:
            # definisco il fattore moltiplicativo in base al tipo di strada
            if r.tipo_strada == 'statale':
                fattore = 1.5
            elif r.tipo_strada == 'sterrata':
                fattore = 2
            else:
                fattore = 1

            # chiamo u e v i rispettivi magazzini collegati da una rotta
            # da rotta ho solo id --> uso dict in modo che i nodi siano oggetti
            u = self._dict_magazzini[r.id_magazzino1]
            v = self._dict_magazzini[r.id_magazzino2]

            # calcolo il peso moltiplicando distanza e fattore e poi lo aggiungo alla lista
            peso = float(r.distanza) * fattore
            self._pesi.append(peso)

            # creo un arco nel grafo con peso appena calcolato
            self.G.add_edge(u, v, peso = peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO

        # per trovare peso massimo e minimo sfrutto funzioni built-in per le liste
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

        # inizializzo una lista per i maggiori e una per i minori
        list_greater = []
        list_lesser = []

        # per ogni arco nella lista di archi
        for edge in list(self.G.edges):
            # se l'arco ha un peso superiore alla soglia inserita
            if self.G.edges[edge]['peso'] > soglia:
                # aggiungo alla lista di maggiori
                list_greater.append(edge)
            else:
                # altrimenti aggiungo alla lista di minori/uguali
                list_lesser.append(edge)

        return len(list_lesser), len(list_greater)

    def get_all_magazzini(self):
        """
        Funzione per popolare la lista e il dizionario di magazzini
        """

        # richiamo funzione DAO per popolare lista
        self._lista_magazzini = DAO.read_all_magazzini()

        # dizionario con chiave = id e valore = oggetto magazzino
        for m in self._lista_magazzini:
            self._dict_magazzini[m.id] = m

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    # -- ALGORITMO TRAMITE FUNZIONI NETWORKX --
    def get_cammino_minimo_nx(self, soglia):

        # creo un sottografo con i soli nodi collegati da archi con peso maggiore della soglia
        G_filtrato = nx.subgraph_view(self.G, filter_edge = lambda u, v : self.G.edges[u,v]['peso']> float(soglia))

        # il cammino è dato dalla funzione shortest path, a cui passo il sottografo
        cammino = nx.shortest_path(G_filtrato, weight = 'peso')

        # restituisco lista di nodi
        return list(cammino)

    # -- ALGORITMO TRAMITE RICORSIONE --
    def get_cammino_minimo(self, soglia):

        #inizializzo lista per contenere cammino minimo e variabile peso per effettuare confronti
        self._cammino_min = []
        self._peso_min = float('inf') # dovendo trovare il minimo setto a infinito

        # per ogni nodo nella lista di nodi del grafo
        for nodo in list(self.G.nodes()):
            # chiamo la ricorsione passando il nodo (sorgente), il cammino parziale (il nodo da solo), il peso accumulato e la soglia del peso
            self._ricorsione(nodo,[nodo], 0, float(soglia))

        # inizializzo lista vuota per contenere i pesi degli archi del cammino minimo
        pesi = []

        # contatore fino a lunghezza del cammino -1
        for m in range(len(self._cammino_min)-1):
            # aggiungo a pesi il peso dell'arco tra un nodo e il successivo
            pesi.append(self.G[self._cammino_min[m]][self._cammino_min[m+1]]['peso'])

        # restituisco il cammino minimo (superfluo perchè accessibile anche da controller) e lista di pesi
        return self._cammino_min, pesi

    def _ricorsione(self, nodo_sorgente, parziale, peso, soglia):

        # clausola di interruzione: trovo un cammino non banale, con peso inferiore al minimo trovato finora
        if len(parziale) >= 3 and peso < self._peso_min:
            self._peso_min = peso # aggiorno peso
            self._cammino_min = parziale.copy() # copia!

        # per ogni vicino del nodo sorgente
        for vicino in self.G.neighbors(nodo_sorgente):
            # se il vicino non è ancora stato visitato e il peso dell'arco con il nodo sorgente è superiore alla soglia
            if vicino not in parziale and self.G[nodo_sorgente][vicino]['peso'] >= soglia:
                # incremento il peso totale aggiungendo quello dell'arco
                peso += self.G[nodo_sorgente][vicino]['peso']
                # se il peso che trovo è maggiore del minimo trovato, so che è superfluo andare avanti
                if peso > self._peso_min:
                    return

                # aggiungo il vicino al cammino parziale
                parziale.append(vicino)
                # richiamo la ricorsione passando come nodo sorgente il vicino
                self._ricorsione(vicino, parziale, peso, soglia)

                # backtracking su cammino parziale e peso totale
                parziale.pop()
                peso -= self.G[nodo_sorgente][vicino]['peso']
