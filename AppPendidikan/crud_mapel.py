# crud_mapel.py
import mysql.connector

# --- KONEKSI DATABASE ---
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # sesuaikan jika MySQL kamu pakai password
        database="db_pendidikan"
    )

# --- TAMBAH DATA ---
def insert_mapel(id_mapel, nama_mapel, kd_guru):
    conn = connect()
    cur = conn.cursor()
    sql = """
        INSERT INTO mapel (id_mapel, nama_mapel, kd_guru)
        VALUES (%s, %s, %s)
    """
    cur.execute(sql, (id_mapel, nama_mapel, kd_guru))
    conn.commit()
    conn.close()

# --- TAMPIL DATA ---
def select_all_mapel():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id_mapel, nama_mapel, kd_guru FROM mapel")
    result = cur.fetchall()
    conn.close()
    return result

# --- UPDATE DATA ---
def update_mapel(id_mapel, nama_mapel, kd_guru):
    conn = connect()
    cur = conn.cursor()
    sql = """
        UPDATE mapel
        SET nama_mapel=%s, kd_guru=%s
        WHERE id_mapel=%s
    """
    cur.execute(sql, (nama_mapel, kd_guru, id_mapel))
    conn.commit()
    conn.close()

# --- HAPUS DATA ---
def delete_mapel(id_mapel):
    conn = connect()
    cur = conn.cursor()
    sql = "DELETE FROM mapel WHERE id_mapel=%s"
    cur.execute(sql, (id_mapel,))
    conn.commit()
    conn.close()
