from database.dao import DAO
import networkx as nx
from model.collegamento import Collegamento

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

        #Controllo se le filiali sono già state caricate dal database
        if self._nodes is not None:
            pass
        else:  #solo se non già fatto carico le filali dal databse
            self._nodes= DAO.read_all_filiali()

        #Leggo dal database tutti i bonifici
        bonifici = DAO.read_all_bonifici()


        self.G.clear()

        #Inserisco nel grafo tutte le filiali come nodi
        self.G.add_nodes_from(self._nodes)

        self._edges = []

        filiali_per_id={}  #Dizionario per associare a ogni id di filiale l'oggetto filiale corrispondente
        for filiale in self._nodes:
            filiali_per_id[filiale.id] = filiale

        collegamenti_filiali = {}  #Dizionario che conterrà i bonifici raggruppati per coppia di filiali

        #Raggruppo tutti i bonifici per coppia di filiali
        for bonifico in bonifici:
            id_origine = bonifico['id_filiale_origine']
            id_destinazione = bonifico['id_filiale_destinazione']
            importo = float(bonifico['importo'])

            if id_origine < id_destinazione:
                coppia = (id_origine, id_destinazione)
            else:
                coppia = (id_destinazione, id_origine)

            #Se la coppia non è ancora presente creo una lista vuota per raccogliere gli importi ti tutti i bonifici effettuati
            if coppia not in collegamenti_filiali:
                collegamenti_filiali[coppia] = []
            collegamenti_filiali[coppia].append(importo)

        #Calcolo la media degli importi per ogni coppia di filiali e inserisco nel grafo
        #solo gli archi che superano il valore indicato dall'utente
        for coppia, lista_importi in collegamenti_filiali.items():
            tot_importo = 0.0
            for importo in lista_importi:
                tot_importo += importo

            count = len(lista_importi)
            media = tot_importo / count

            if media >= threshold:
                id_1 = coppia[0]
                id_2 = coppia[1]

                #Recupero attraverso il dizionario gli oggetti Filiale corrispondenti agli id
                f1 = filiali_per_id.get(id_1)
                f2 = filiali_per_id.get(id_2)

                #Se entrambe le filiali vengono trovate creo un arco tra di esse con peso la media degli importi
                if f1 is not None and f2 is not None:
                    self.G.add_edge(f1, f2, weight=media)

                    #Creo un oggetto Collegamento e lo aggiungo alla lista _edges
                    nuovo_collegamento = Collegamento(f1, f2, media)
                    self._edges.append(nuovo_collegamento)

        return self.G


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
        return self.G.number_of_nodes()


    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """

        return self._edges



