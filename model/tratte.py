from dataclasses import dataclass

@dataclass
class Tratte: #Definisco la classe Tratte con gli id delle due stazioni collegate
    id_stazione1:int
    id_stazione2:int

    def __str__(self): #Definisco come stampare la tratta
        return (f"{self.id_stazione1} {self.id_stazione2}")

    def __hash__(self): #Creo l'hash usando la coppia dei due id, fondamentale per il grafo
        return hash((self.id_stazione1, self.id_stazione2))
