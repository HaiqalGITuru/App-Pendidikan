from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crud_nilai import CrudNilai

class FormNilai(QWidget):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load("formNilai.ui", self)
        self.crud = CrudNilai()

        # Tombol
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnUbah.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)

        self.tampil_data()

    def tampil_data(self):
        data = self.crud.tampil_data()
        self.ui.tableWidget.setRowCount(0)
        for row_num, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_num)
            for col_num, cell_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_num, col_num, QTableWidgetItem(str(cell_data)))

    def simpan_data(self):
        id_guru = self.ui.cmbIDGuru.currentText()
        kd_kls = self.ui.cmbKodeKelas.currentText()
        id_siswa = self.ui.cmbIDSiswa.currentText()
        nilai_latihan = self.ui.editNilaiLatihan.text()
        nilai_uas = self.ui.editNilaiUAS.text()
        nilai_akhir = self.ui.editNilaiAkhir.text()
        ket = self.ui.editKeterangan.toPlainText()

        data = (id_guru, kd_kls, id_siswa, nilai_latihan, nilai_uas, nilai_akhir, ket)
        self.crud.tambah_data(data)
        QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
        self.tampil_data()

    def ubah_data(self):
        id_guru = self.ui.cmbIDGuru.currentText()
        kd_kls = self.ui.cmbKodeKelas.currentText()
        id_siswa = self.ui.cmbIDSiswa.currentText()
        nilai_latihan = self.ui.editNilaiLatihan.text()
        nilai_uas = self.ui.editNilaiUAS.text()
        nilai_akhir = self.ui.editNilaiAkhir.text()
        ket = self.ui.editKeterangan.toPlainText()

        data = (nilai_latihan, nilai_uas, nilai_akhir, ket, id_guru, kd_kls, id_siswa)
        self.crud.ubah_data(data)
        QMessageBox.information(self, "Sukses", "Data berhasil diubah!")
        self.tampil_data()

    def hapus_data(self):
        id_guru = self.ui.cmbIDGuru.currentText()
        kd_kls = self.ui.cmbKodeKelas.currentText()
        id_siswa = self.ui.cmbIDSiswa.currentText()

        self.crud.hapus_data(id_guru, kd_kls, id_siswa)
        QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
        self.tampil_data()

if __name__ == "__main__":
    app = QApplication([])
    window = FormNilai()
    window.show()
    app.exec()
