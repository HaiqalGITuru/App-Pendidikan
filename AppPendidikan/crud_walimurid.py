import mysql.connector

class CrudWaliMurid:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_pendidikan"
        )
        self.cursor = self.conn.cursor()

    def tampil(self):
        self.cursor.execute("SELECT * FROM i_wali_murid")
        return self.cursor.fetchall()

    def simpan(self, id_walimurid, nama_walimurid):
        sql = "INSERT INTO i_wali_murid (id_walimurid, nama_walimurid) VALUES (%s, %s)"
        val = (id_walimurid, nama_walimurid)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def ubah(self, id_walimurid, nama_walimurid):
        sql = "UPDATE i_wali_murid SET nama_walimurid=%s WHERE id_walimurid=%s"
        val = (nama_walimurid, id_walimurid)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def hapus(self, id_walimurid):
        sql = "DELETE FROM i_wali_murid WHERE id_walimurid=%s"
        val = (id_walimurid,)
        self.cursor.execute(sql, val)
        self.conn.commit()
