from dataclasses import dataclass

@dataclass
class Stazione: #Definisco la classe Stazione con gli stessi attributi della tabella del database
    id: int
    id:int
    nome: str
    localita:str
    altitudine:int
    binari:int
    attiva:int

    def __str__(self): #Definisco come stampare l'oggetto stazione
        return (f"{self.id}-{self.nome}-{self.localita}-{self.altitudine}-{self.binari}-{self.attiva}")

    def __hash__(self): #Creo l'hash basato sull'id, fondamentale per il grafo
        return hash(self.id)

    def __eq__(self, other): #Confronto due stazioni verificando che abbiano lo stesso id
        return isinstance(other, Stazione) and self.id == other.id
