import mysql.connector

# --- KONFIGURASI KONEKSI DATABASE ---
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # ganti sesuai username MySQL kamu
        password="",          # isi password MySQL kamu (jika ada)
        database="db_pendidikan"
    )


# --- TAMBAH DATA GURU ---
def insert_guru(id_guru, nama_guru, alamat_guru, nip):
    conn = connect()
    cur = conn.cursor()
    sql = "INSERT INTO guru (id_guru, nama_guru, alamat_guru, nip, created_at) VALUES (%s, %s, %s, %s, NOW())"
    cur.execute(sql, (id_guru, nama_guru, alamat_guru, nip))
    conn.commit()
    conn.close()


# --- TAMPILKAN SEMUA DATA ---
def fetch_all():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id_guru, nama_guru, alamat_guru, nip FROM guru")
    rows = cur.fetchall()
    conn.close()
    return rows


# --- UPDATE DATA GURU ---
def update_guru(id_guru, nama_guru, alamat_guru, nip):
    conn = connect()
    cur = conn.cursor()
    sql = "UPDATE guru SET nama_guru=%s, alamat_guru=%s, nip=%s WHERE id_guru=%s"
    cur.execute(sql, (nama_guru, alamat_guru, nip, id_guru))
    conn.commit()
    conn.close()


# --- HAPUS DATA GURU ---
def delete_guru(id_guru):
    conn = connect()
    cur = conn.cursor()
    sql = "DELETE FROM guru WHERE id_guru=%s"
    cur.execute(sql, (id_guru,))
    conn.commit()
    conn.close()
