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
                durata=float(row['durata'])/60000
            )

            result.append(album)

        finally:
          cursor.close()
          cnx.close()

        return result


    @staticmethod
    def archi():

        cnx=DBConnect.get_connection()

        result=[]

        if cnx is None:
            print('database non trovato')
            return None

        cursor=cnx.cursor(dictionary=True)


        try:
            query= """ SELECT DISTINCT a1.id  as a1 , a2.id as a2
                       FROM album a1 , playlist_track pt1 , track t1, album a2, playlist_track pt2, track t2 
                       where a1.id = t1.album_id  and t1.id =pt1.track_id and a2.id = t2.album_id  and t2.id =pt2.track_id 
                       and pt1.playlist_id =pt2.playlist_id  and a1.id <a2.id """

            cursor.execute(query)
            for row in cursor:
                a1=row['a1']
                a2=row['a2']

                result.append((a1,a2))

        finally:
            cursor.close()
            cnx.close()

        return result







