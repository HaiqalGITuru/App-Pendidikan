import mysql.connector
from mysql.connector import Error

class CrudNilai:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',        # ganti jika pakai password
                database='db_pendidikan'
            )
            self.cursor = self.conn.cursor()
            print("Koneksi ke database berhasil.")
        except Error as e:
            print(f"Error: {e}")

    def tampil_data(self):
        query = "SELECT * FROM nilai"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def tambah_data(self, data):
        query = """
            INSERT INTO nilai (id_guru, kd_kls, id_siswa, nilai_latihan, nilai_uas, nilai_akhir, ket)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        self.cursor.execute(query, data)
        self.conn.commit()

    def ubah_data(self, data):
        query = """
            UPDATE nilai
            SET nilai_latihan=%s, nilai_uas=%s, nilai_akhir=%s, ket=%s
            WHERE id_guru=%s AND kd_kls=%s AND id_siswa=%s
        """
        self.cursor.execute(query, data)
        self.conn.commit()

    def hapus_data(self, id_guru, kd_kls, id_siswa):
        query = "DELETE FROM nilai WHERE id_guru=%s AND kd_kls=%s AND id_siswa=%s"
        self.cursor.execute(query, (id_guru, kd_kls, id_siswa))
        self.conn.commit()

    def __del__(self):
        self.conn.close()
