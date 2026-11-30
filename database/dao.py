from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    def read_all_filiali(self):
        connection = DBConnect.get_connection()
        try:
            cursor = connection.cursor(dictionary=True)
            try:
                query = 'SELECT * FROM filialE'
                cursor.execute(query)

                result = []
                for row in cursor:
                    result.append(row)
                return result

            finally:
                cursor.close()
        finally:
            connection.close()



    def read_all_bonifici(self):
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









    # TODO