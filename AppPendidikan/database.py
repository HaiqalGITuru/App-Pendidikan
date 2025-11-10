# This Python file uses the following encoding: utf-8
import mysql.connector
from mysql.connector import Error
from PySide6.QtWidgets import QMessageBox

class Database:
    """Class untuk handle koneksi database MySQL"""

    def __init__(self):
        self.host = "localhost"
        self.user = "root"  # Sesuaikan dengan user MySQL Anda
        self.password = ""  # Sesuaikan dengan password MySQL Anda
        self.database = "db_pendidikan"
        self.connection = None
        self.cursor = None

    def connect(self):
        """Membuat koneksi ke database"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )

            if self.connection.is_connected():
                self.cursor = self.connection.cursor()
                print("Berhasil terkoneksi ke database MySQL")
                return True

        except Error as e:
            print(f"Error saat koneksi ke database: {e}")
            QMessageBox.critical(None, "Error Database",
                               f"Gagal terkoneksi ke database!\n\nError: {e}")
            return False

    def disconnect(self):
        """Menutup koneksi database"""
        if self.connection and self.connection.is_connected():
            if self.cursor:
                self.cursor.close()
            self.connection.close()
            print("Koneksi database ditutup")

    def execute_query(self, query, params=None):
        """Menjalankan query INSERT, UPDATE, DELETE"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            self.connection.commit()
            return True

        except Error as e:
            print(f"Error execute query: {e}")
            QMessageBox.critical(None, "Error Query",
                               f"Gagal menjalankan query!\n\nError: {e}")
            self.connection.rollback()
            return False

    def fetch_data(self, query, params=None):
        """Menjalankan query SELECT dan mengembalikan data"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            result = self.cursor.fetchall()
            return result

        except Error as e:
            print(f"Error fetch data: {e}")
            QMessageBox.critical(None, "Error Query",
                               f"Gagal mengambil data!\n\nError: {e}")
            return None

    def fetch_one(self, query, params=None):
        """Menjalankan query SELECT dan mengembalikan satu baris data"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            result = self.cursor.fetchone()
            return result

        except Error as e:
            print(f"Error fetch one: {e}")
            return None

    def get_column_names(self, table_name):
        """Mendapatkan nama kolom dari tabel"""
        try:
            query = f"SHOW COLUMNS FROM {table_name}"
            self.cursor.execute(query)
            columns = [column[0] for column in self.cursor.fetchall()]
            return columns

        except Error as e:
            print(f"Error get columns: {e}")
            return None

    def test_connection(self):
        """Testing koneksi database"""
        if self.connect():
            db_info = self.connection.get_server_info()
            print(f"Terkoneksi ke MySQL Server versi {db_info}")

            self.cursor.execute("SELECT DATABASE();")
            record = self.cursor.fetchone()
            print(f"Database yang digunakan: {record[0]}")

            self.disconnect()
            return True
        return False


# Instance global database
db = Database()


def init_database():
    """Inisialisasi koneksi database saat aplikasi dimulai"""
    return db.connect()


def close_database():
    """Menutup koneksi database saat aplikasi ditutup"""
    db.disconnect()


# Fungsi helper untuk operasi database umum
def insert_data(table, data):
    """
    Insert data ke tabel
    data: dictionary dengan key=nama_kolom, value=nilai
    """
    columns = ', '.join(data.keys())
    placeholders = ', '.join(['%s'] * len(data))
    query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
    return db.execute_query(query, tuple(data.values()))


def update_data(table, data, condition):
    """
    Update data di tabel
    data: dictionary dengan key=nama_kolom, value=nilai
    condition: string kondisi WHERE (misal: "id = 1")
    """
    set_clause = ', '.join([f"{key} = %s" for key in data.keys()])
    query = f"UPDATE {table} SET {set_clause} WHERE {condition}"
    return db.execute_query(query, tuple(data.values()))


def delete_data(table, condition):
    """
    Delete data dari tabel
    condition: string kondisi WHERE (misal: "id = 1")
    """
    query = f"DELETE FROM {table} WHERE {condition}"
    return db.execute_query(query)


def get_all_data(table):
    """Mengambil semua data dari tabel"""
    query = f"SELECT * FROM {table}"
    return db.fetch_data(query)


def search_data(table, column, keyword):
    """
    Mencari data di tabel berdasarkan keyword
    """
    query = f"SELECT * FROM {table} WHERE {column} LIKE %s"
    return db.fetch_data(query, (f"%{keyword}%",))
