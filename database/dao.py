from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def read_all_magazzini():

        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = ("""SELECT *
                    FROM magazzino""")
        cursor.execute(query)

        result = []
        for row in cursor:
            magazzino = Magazzino(**row)
            result.append(magazzino)

        return result

    @staticmethod
    def read_rotte_per_year(soglia):

        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = ("""SELECT *
                    FROM rotta
                    WHERE anno<=%s""")
        cursor.execute(query, (soglia,))

        result = []
        for row in cursor:
            rotta = Rotta(**row)
            result.append(rotta)

        return result
