from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_filiali():
        connection = DBConnect.get_connection()
        try:
            cursor = connection.cursor(dictionary=True)
            try:
                query = 'SELECT * FROM filiale'
                cursor.execute(query)

                result = []
                for row in cursor:
                    f = Filiale(row['id'], row['codice'], row['nome'], row['citta'], row['provincia'], row['latitudine'], row['longitudine'])
                    result.append(f)
                return result

            finally:
                cursor.close()
        finally:
            connection.close()


    @staticmethod
    def read_all_bonifici():
        connection = DBConnect.get_connection()

        try:
            cursor = connection.cursor(dictionary=True)
            try:
                query = ('''SELECT id_filiale_origine, id_filiale_destinazione, importo
                          FROM bonifico''')

                cursor.execute(query)

                result = []

                for row in cursor:
                    result.append(row)
                return result

            finally:
                cursor.close()

        finally:
            connection.close()

