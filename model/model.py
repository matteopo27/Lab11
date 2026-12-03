import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_stazioni=None #Inizializzo a None la lista delle stazioni
        self._dizionario_stazioni={} #Creo un dizionario vuoto per associare ogni id alla sua stazione

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G = nx.Graph() #Ricreo il grafo vuoto ogni volta che calcolo le tratte per un nuovo anno

        if self._lista_stazioni is None: #Controllo se le stazioni non sono ancora state caricate dal database
            self._lista_stazioni = DAO.read_all_stazioni() #Carico tutte le stazioni tramite il DAO

            for s in self._lista_stazioni: #Scorro la lista delle stazioni
                self._dizionario_stazioni[s.id]=s #Salvo nel dizionario ogni stazione usando il suo id come chiave

        lista_tratte=DAO.read_all_tratte(year) #Recupero dal DAO le tratte inaugurate fino all'anno indicato

        for t in lista_tratte: #Scorro tutte le tratte recuperate
            u=self._dizionario_stazioni.get(t.id_stazione1) #Ricavo dal dizionario l'oggetto della prima stazione
            v=self._dizionario_stazioni.get(t.id_stazione2) #Ricavo dal dizionario l'oggetto della seconda stazione
            if u is not None and v is not None: #Controllo che entrambe le stazioni esistano nel dizionario
                self.G.add_edge(u, v) #Aggiungo l'arco al grafo


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO

        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO

        a=self.metodo_dfs_tree(start)
        b=self.metodo_ricorsione(start)

        return b



    def metodo_dfs_tree(self,nodo_start):

        albero=nx.dfs_tree(self.G,nodo_start) #Ricavo l'albero di visita in profondità partendo dal nodo_start
        lista_nodi=list(albero.nodes()) #Trasformo i nodi dell'albero in una lista
        lista_nodi.remove(nodo_start) #Tolgo la stazione di partenza come richiesto
        return lista_nodi #Restituisco la lista delle stazioni raggiungibili



    def metodo_ricorsione(self,nodo_start):
        visitati=set() #Creo l'insieme che uso per tener traccia dei nodi già visitati
        elenco_nodi=[] #Creo la lista per ordinare i nodi visitati

        def ricorsione(nodo):
            visitati.add(nodo) #Aggiungo il nodo corrente all'insieme dei visitati
            elenco_nodi.append(nodo) #Aggiungo il nodo corrente alla lista ordinata
            for vicino in self.G.neighbors(nodo): #Scorro tutti i vicini collegati al nodo corrente
                if vicino not in visitati: #Controllo se il vicino non è ancora stato visitato
                    ricorsione(vicino) #Richiamo la funzione ricorsiva sul vicino
        ricorsione(nodo_start) #Avvio la visita partendo dal nodo_start
        elenco_nodi.remove(nodo_start) #Tolgo la stazione di partenza dall'elenco finale
        return elenco_nodi #Restituisco la lista delle stazioni raggiungibili


