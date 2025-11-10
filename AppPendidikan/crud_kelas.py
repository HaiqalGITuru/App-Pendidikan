# crud_kelas.py
import mysql.connector

# --- KONEKSI DATABASE ---
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # sesuaikan kalau ada password
        database="db_pendidikan"
    )

# --- TAMBAH DATA ---
def insert_kelas(kd_kls, nama_kls, id_guru, id_siswa):
    conn = connect()
    cur = conn.cursor()
    sql = """
        INSERT INTO kelas (kd_kls, nama_kls, id_guru, id_siswa)
        VALUES (%s, %s, %s, %s)
    """
    cur.execute(sql, (kd_kls, nama_kls, id_guru, id_siswa))
    conn.commit()
    conn.close()

# --- AMBIL SEMUA DATA ---
def get_all_kelas():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM kelas")
    result = cur.fetchall()
    conn.close()
    return result

# --- UPDATE DATA ---
def update_kelas(kd_kls, nama_kls, id_guru, id_siswa):
    conn = connect()
    cur = conn.cursor()
    sql = """
        UPDATE kelas
        SET nama_kls=%s, id_guru=%s, id_siswa=%s
        WHERE kd_kls=%s
    """
    cur.execute(sql, (nama_kls, id_guru, id_siswa, kd_kls))
    conn.commit()
    conn.close()

# --- HAPUS DATA ---
def delete_kelas(kd_kls):
    conn = connect()
    cur = conn.cursor()
    sql = "DELETE FROM kelas WHERE kd_kls=%s"
    cur.execute(sql, (kd_kls,))
    conn.commit()
    conn.close()
