import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crud_jadwal import insert_jadwal, fetch_all, update_jadwal, delete_jadwal

class FormJadwal(QWidget):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load("formJadwal.ui")
        self.ui.show()

        # Hubungkan tombol
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnUbah.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)

        self.tampil_data()

    def tampil_data(self):
        data = fetch_all()
        self.ui.tableWidget.setRowCount(len(data))
        self.ui.tableWidget.setColumnCount(6)
        self.ui.tableWidget.setHorizontalHeaderLabels(["ID Guru", "ID Mapel", "ID Siswa", "Kode Kelas", "Hari", "Jam"])

        for row_idx, row_data in enumerate(data):
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def simpan_data(self):
        id_guru = self.ui.comboGuru.currentText()
        id_mapel = self.ui.comboMapel.currentText()
        id_siswa = self.ui.comboSiswa.currentText()
        kd_kls = self.ui.comboKelas.currentText()
        hari = self.ui.comboHari.currentText()
        jam = self.ui.timeEdit.text()

        try:
            insert_jadwal(id_guru, id_mapel, id_siswa, kd_kls, hari, jam)
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan.")
            self.tampil_data()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def ubah_data(self):
        id_guru = self.ui.comboGuru.currentText()
        id_mapel = self.ui.comboMapel.currentText()
        id_siswa = self.ui.comboSiswa.currentText()
        kd_kls = self.ui.comboKelas.currentText()
        hari = self.ui.comboHari.currentText()
        jam = self.ui.timeEdit.text()

        try:
            update_jadwal(id_guru, id_mapel, id_siswa, kd_kls, hari, jam)
            QMessageBox.information(self, "Sukses", "Data berhasil diubah.")
            self.tampil_data()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def hapus_data(self):
        id_guru = self.ui.comboGuru.currentText()

        try:
            delete_jadwal(id_guru)
            QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
            self.tampil_data()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormJadwal()
    sys.exit(app.exec())
