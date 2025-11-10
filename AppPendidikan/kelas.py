# kelas.py
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtUiTools import QUiLoader
from crud_kelas import insert_kelas, get_all_kelas, update_kelas, delete_kelas

class FormKelas(QWidget):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load("formKelas.ui", self)

        # Tombol
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnUbah.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)

        # Load data awal
        self.load_data()

    # --- SIMPAN DATA ---
    def simpan_data(self):
        kd_kls = self.ui.editKodeKelas.text()
        nama_kls = self.ui.editNamaKelas.text()
        id_guru = self.ui.cmbIDGuru.currentText()
        id_siswa = self.ui.cmbIDSiswa.currentText()

        if kd_kls == "" or nama_kls == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        insert_kelas(kd_kls, nama_kls, id_guru, id_siswa)
        QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
        self.load_data()
        self.clear_form()

    # --- UBAH DATA ---
    def ubah_data(self):
        kd_kls = self.ui.editKodeKelas.text()
        nama_kls = self.ui.editNamaKelas.text()
        id_guru = self.ui.cmbIDGuru.currentText()
        id_siswa = self.ui.cmbIDSiswa.currentText()

        update_kelas(kd_kls, nama_kls, id_guru, id_siswa)
        QMessageBox.information(self, "Sukses", "Data berhasil diubah!")
        self.load_data()
        self.clear_form()

    # --- HAPUS DATA ---
    def hapus_data(self):
        kd_kls = self.ui.editKodeKelas.text()
        if kd_kls == "":
            QMessageBox.warning(self, "Peringatan", "Masukkan kode kelas yang akan dihapus!")
            return

        delete_kelas(kd_kls)
        QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
        self.load_data()
        self.clear_form()

    # --- TAMPILKAN DATA DI TABEL ---
    def load_data(self):
        data = get_all_kelas()
        self.ui.tableWidget.setRowCount(0)
        for row_number, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_number)
            for column_number, data_item in enumerate(row_data):
                self.ui.tableWidget.setItem(row_number, column_number,
                    self.ui.tableWidgetItem(str(data_item)))

    def clear_form(self):
        self.ui.editKodeKelas.clear()
        self.ui.editNamaKelas.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormKelas()
    window.show()
    sys.exit(app.exec())
