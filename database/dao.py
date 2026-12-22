from unittest import result

from database.DB_connect import DBConnect
from model.album import Album

class DAO:
    @staticmethod
    def query_esempio():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM esempio """

        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def minuti(d,):

        cnx=DBConnect.get_connection()
        result = []

        if cnx is None:
            print('database non trovato')

            return None

        cursor=cnx.cursor(dictionary=True)

        try:

         query= """ SELECT a.id, a.artist_id, a.title , sum(t.milliseconds) as durata
                    from album a, track t 
                    where a.id=t.album_id 
                    group by a.id,a.artist_id ,a.title 
                    HAVING durata > %s
                    """

         cursor.execute(query,(d*60000,))

         for row in cursor:
            album = Album(
                id=row['id'],
                title=row['title'],
                artist_id=row['artist_id'],
                durata=row['durata']
            )

            result.append(album)

        finally:
          cursor.close()
          cnx.close()

        return result

