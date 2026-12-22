from unittest import result

from database.DB_connect import DBConnect
from model.track import Track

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


    def minuti(self,d,):

        cnx=DBConnect.get_connection()
        result = []

        if cnx is None:
            print('database non trovato')

            return None

        cursor=cnx.cursor(dictionary=True)

        try:

         query= """ SELECT id 
                  from album as  a
                   where a.id>%S
                    """

         cursor.execute(query)

         for row in cursor:
            track=Track(
                id=row['id'],
                title=row['title'],
                artist_id=row['artist_id']
            )

            result.append(track)

        finally:
          cursor.close()
          cnx.close()

        return result











