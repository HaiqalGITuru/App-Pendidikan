import mysql.connector

class CrudSiswa:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",           # ganti jika username MySQL-mu berbeda
            password="",           # isi password MySQL jika ada
            database="db_pendidikan"
        )
        self.cursor = self.conn.cursor()

    # --- CREATE ---
    def tambah_siswa(self, nis, nama_siswa, alamat, wali_murid):
        sql = "INSERT INTO siswa (nis, nama_siswa, alamat, wali_murid) VALUES (%s, %s, %s, %s)"
        val = (nis, nama_siswa, alamat, wali_murid)
        self.cursor.execute(sql, val)
        self.conn.commit()

    # --- READ ---
    def tampilkan_semua(self):
        self.cursor.execute("SELECT id_siswa, nis, nama_siswa, alamat, wali_murid FROM siswa")
        return self.cursor.fetchall()

    # --- UPDATE ---
    def ubah_siswa(self, id_siswa, nis, nama_siswa, alamat, wali_murid):
        sql = "UPDATE siswa SET nis=%s, nama_siswa=%s, alamat=%s, wali_murid=%s WHERE id_siswa=%s"
        val = (nis, nama_siswa, alamat, wali_murid, id_siswa)
        self.cursor.execute(sql, val)
        self.conn.commit()

    # --- DELETE ---
    def hapus_siswa(self, id_siswa):
        sql = "DELETE FROM siswa WHERE id_siswa=%s"
        self.cursor.execute(sql, (id_siswa,))
        self.conn.commit()

    # --- CLOSE CONNECTION ---
    def __del__(self):
        self.cursor.close()
        self.conn.close()
