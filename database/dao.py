from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.bonifico import Bonifico

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM filiale """
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=float(row["latitudine"]),
                    longitudine=float(row["longitudine"]))
                result.append(filiale)
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_bonifici():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT *
                FROM bonifico
                WHERE id_filiale_origine IS NOT NULL
                  AND id_filiale_destinazione IS NOT NULL
                """
        try:
            cursor.execute(query)
            for row in cursor:
                bonifico = Bonifico(
                    id=row["id"],
                    id_banca=row["id_banca"],
                    codice_operazione=row["codice_operazione"],
                    id_filiale_origine=row["id_filiale_origine"],
                    id_filiale_destinazione=row["id_filiale_destinazione"],
                    data_disposizione=row["data_disposizione"],
                    commissione=float(row["commissione"]),
                    data_accredito=row["data_accredito"],
                    importo=float(row["importo"]))
                result.append(bonifico)
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result