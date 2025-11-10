# --- Import library ---
import mysql.connector
# from datetime import datetime

# --- KONEKSI DATABASE ---
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # sesuaikan kalau ada password
        database="db_pendidikan"
    )

# --- TAMBAH DATA ---
def insert_jadwal(id_guru, id_mapel, id_siswa, kd_kls, hari, jam):
    conn = connect()
    cur = conn.cursor()
    sql = """
        INSERT INTO jadwal (id_guru, id_mapel, id_siswa, kd_kls, hari, jam)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cur.execute(sql, (id_guru, id_mapel, id_siswa, kd_kls, hari, jam))
    conn.commit()
    conn.close()

# --- TAMPILKAN SEMUA DATA ---
def fetch_all():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id_guru, id_mapel, id_siswa, kd_kls, hari, jam FROM jadwal")
    rows = cur.fetchall()
    conn.close()
    return rows

# --- UPDATE DATA ---
def update_jadwal(id_guru, id_mapel, id_siswa, kd_kls, hari, jam):
    conn = connect()
    cur = conn.cursor()
    sql = """
        UPDATE jadwal
        SET id_mapel=%s, id_siswa=%s, kd_kls=%s, hari=%s, jam=%s
        WHERE id_guru=%s
    """
    cur.execute(sql, (id_mapel, id_siswa, kd_kls, hari, jam, id_guru))
    conn.commit()
    conn.close()

# --- HAPUS DATA ---
def delete_jadwal(id_guru):
    conn = connect()
    cur = conn.cursor()
    sql = "DELETE FROM jadwal WHERE id_guru=%s"
    cur.execute(sql, (id_guru,))
    conn.commit()
    conn.close()
