from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_branches():
        result = []
        connection = DBConnect.get_connection()
        if connection is None: raise RuntimeError("Errore di connessione al DataBase")
        cursor = connection.cursor(dictionary=True)

        query = "select * from filiale"
        cursor.execute(query)

        for branch in cursor.fetchall(): result.append(Filiale(**branch))

        cursor.close()
        connection.close()

        return result

    @staticmethod
    def get_bankTransfertAverages():
        connection = DBConnect.get_connection()
        if connection is None: raise RuntimeError("Errore di connessione al DataBase")
        cursor = connection.cursor(dictionary=True)

        query = """select avg(b.importo) as avg, b.id_filiale_origine as src, b.id_filiale_destinazione as dst
                   from bonifico b
                    group by b.id_filiale_origine, b.id_filiale_destinazione"""

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()

        return result

if __name__ == "__main__":
    bonifici_medi = DAO.get_bankTransfertAverages()
    print(bonifici_medi)