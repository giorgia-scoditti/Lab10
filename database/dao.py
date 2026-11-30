from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, codice, nome, citta, provincia, latitudine, longitudine FROM filiale")
                result = []
                for row in cursor:
                    filiale = Filiale(row["id"], row["codice"], row["nome"], row["citta"], row["provincia"], row["latitudine"], row["longitudine"])
                    result.append(filiale)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_all_collegamenti():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT id, id_banca, codice_operazione, id_filiale_origine, id_filiale_destinazione, data_disposizione, commissione, data_accredito, importo 
                           FROM bonifico
                        """
                cursor.execute(query)
                result = []
                for row in cursor:
                    bonifico = Bonifico(**row)
                    result.append(bonifico)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()