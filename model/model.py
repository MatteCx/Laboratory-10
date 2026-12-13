from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        branches = DAO.get_branches()
        branches_id_dict = {}
        for b in branches:
            branches_id_dict[b.id] = b
            self.G.add_node(b)
        bankTransfertAverages = DAO.get_bankTransfertAverages()
        for bta in bankTransfertAverages:
            if bta['avg'] >= threshold:
                src, dst = (branches_id_dict[bta['src']], branches_id_dict[bta['dst']])
                #Impossibile un errore nell'individuazione dei due oggetti per via dei vincoli di integrità referenziale del DB
                self.G.add_edge(src, dst, weight=bta['avg'])
                #È sufficiente una query che restituisce un dizionario con 3 valori e utilizzando
                #i risultati delle query fatte in precedenza si arriva al risultato.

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
        #[Filiale di Milano (MI) -> Filiale di Udine (UD)] -- Importo medio per bonifico: € 400.00
        return [f"[{edge[0]} -> {edge[1]}] -- Importo medio per bonifico: € {round(edge[2]['weight'], 2)}" for edge in self.G.edges(data=True)]
