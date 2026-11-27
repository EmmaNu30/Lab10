from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._mappa_filiali={}
        self._aggregati={}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self.G=nx.Graph()
        self._nodes=[]
        self._edges=[]

        filiali=DAO.get_filiali()
        if not filiali:
            return

        for f in filiali:
            self._mappa_filiali[f.id] = f
            self._nodes.append(f)

        self.G.add_nodes_from(self._nodes)

        bonifici = DAO.get_bonifici()
        if not bonifici:
            return

        for b in bonifici:
            #origine=orig e dest=destinazione
            id_orig = b.id_filiale_origine
            id_dest = b.id_filiale_destinazione

            if id_orig == id_dest:
                continue
            if id_orig not in self._mappa_filiali or id_dest not in self._mappa_filiali:
                continue

            if id_orig < id_dest:
                chiave = (id_orig, id_dest)
            else:
                chiave = (id_dest, id_orig)

            if chiave not in self._aggregati:
                self._aggregati[chiave] = {"somma": 0.0, "conteggio": 0}

            self._aggregati[chiave]["somma"] += float(b.importo)
            self._aggregati[chiave]["conteggio"] += 1

        for chiave, dati in self._aggregati.items():
            if dati["conteggio"] > 0:
                media = dati["somma"] / dati["conteggio"]
                if media >= threshold:
                    f1 = self._mappa_filiali[chiave[0]]
                    f2 = self._mappa_filiali[chiave[1]]
                    self.G.add_edge(f1, f2, weight=media)
                    self._edges.append((f1, f2, media))


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        archi_con_peso = []
        for u, v, dati in self.G.edges(data=True):
            peso = dati.get("weight", 0.0)
            archi_con_peso.append((u, v, peso))
        return archi_con_peso