from database.DB_connect import DBConnect
from model.tratte import Tratte #Mi chiamo dal model la classe Tratte
from model.stazione import Stazione #Mi chiamo dal model la classe Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stazioni(): #Definisco la funzione per ricavare le stazioni
        conn= DBConnect.get_connection() #Creo la connessione col database
        cursor=conn.cursor(dictionary=True) #Creo un cursore che mi servirà per ricercare nel database
        query= """ SELECT * FROM stazione""" #Scrivo la query per ottenere i vari campi delle stazioni
        cursor.execute(query) # Eseguo la query

        result=[] #Creo la mia lista vuota che mi servirà per inserire i risultati delle query
        for row in cursor: #Scorro tutte le righe restituite dalla query
            stazione=Stazione(**row) #Creo l'oggetto Stazione con i dati della riga
            result.append(stazione) #Aggiungo alla lista vuota  gli oggetti stazione

        cursor.close() #Chiudo il cursore
        conn.close() #Chiudo la connessione
        return result #Restituisco la lista aggiornata


    @staticmethod
    def read_all_tratte(anno): #Definisco la funzione per ricavare le tratte, passando il parametro esterno anno
        conn= DBConnect.get_connection() #Creo la connessione col database
        cursor=conn.cursor(dictionary=True) #Creo un cursore che mi servirà per ricercare nel database
        #Scrivo la query per ottenere gli id delle stazioni presenti nelle tratte con anno <= del parametro esterno
        query="""SELECT id_stazione1, id_stazione2  
                 FROM tratta 
                 WHERE anno <= %s AND id_stazione1 <> id_stazione2;""" #Svolgo la query per ottenere gli id delle stazioni

        cursor.execute(query,(anno,)) # Eseguo la query

        result=[] #Creo la mia lista vuota che mi servirà per inserire i risultati delle query
        for row in cursor: #Scorro tutte le righe restituite dalla query
            tratta=Tratte(row["id_stazione1"],row["id_stazione2"]) #Creo l'oggetto Tratte con i due id
            result.append(tratta) #Aggiungo alla lista vuota  gli oggetti tratta

        cursor.close() #Chiudo il cursore
        conn.close() #Chiudo la connessione
        return result #Restituisco la lista aggiornata




