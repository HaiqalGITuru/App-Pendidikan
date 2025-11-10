# mapel.py
from PySide6.QtWidgets import QMainWindow, QApplication, QMessageBox
from PySide6.QtUiTools import QUiLoader
import crud_mapel

class FormMapel(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load("formMapel.ui", self)

        # tombol
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnUbah.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)

        # load data ke tabel
        self.load_data()

    def load_data(self):
        data = crud_mapel.select_all_mapel()
        self.ui.tblMapel.setRowCount(0)
        self.ui.tblMapel.setColumnCount(3)
        self.ui.tblMapel.setHorizontalHeaderLabels(["ID Mapel", "Nama Mapel", "Kode Guru"])

        for row_number, row_data in enumerate(data):
            self.ui.tblMapel.insertRow(row_number)
            for column_number, value in enumerate(row_data):
                self.ui.tblMapel.setItem(row_number, column_number,
                    self.ui.tblMapel.itemDelegate().createEditor(self.ui.tblMapel, None, None))
                self.ui.tblMapel.setItem(row_number, column_number,
                    self.ui.tblMapel.itemDelegate().createEditor(self.ui.tblMapel, None, None))
                item = self.ui.tblMapel.model().index(row_number, column_number)
                self.ui.tblMapel.model().setData(item, str(value))

    def simpan_data(self):
        id_mapel = self.ui.txtIDMapel.text()
        nama_mapel = self.ui.txtNamaMapel.text()
        kd_guru = self.ui.cmbKodeGuru.currentText()

        if id_mapel and nama_mapel and kd_guru:
            crud_mapel.insert_mapel(id_mapel, nama_mapel, kd_guru)
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan")
            self.load_data()
        else:
            QMessageBox.warning(self, "Error", "Semua field harus diisi")

    def ubah_data(self):
        id_mapel = self.ui.txtIDMapel.text()
        nama_mapel = self.ui.txtNamaMapel.text()
        kd_guru = self.ui.cmbKodeGuru.currentText()

        if id_mapel:
            crud_mapel.update_mapel(id_mapel, nama_mapel, kd_guru)
            QMessageBox.information(self, "Sukses", "Data berhasil diubah")
            self.load_data()
        else:
            QMessageBox.warning(self, "Error", "ID Mapel harus diisi")

    def hapus_data(self):
        id_mapel = self.ui.txtIDMapel.text()
        if id_mapel:
            crud_mapel.delete_mapel(id_mapel)
            QMessageBox.information(self, "Sukses", "Data berhasil dihapus")
            self.load_data()
        else:
            QMessageBox.warning(self, "Error", "Pilih data yang ingin dihapus")

if __name__ == "__main__":
    app = QApplication([])
    window = FormMapel()
    window.show()
    app.exec()
