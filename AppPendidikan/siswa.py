import sys
from PyQt5 import uic, QtWidgets
from crud_siswa import CrudSiswa

class FormSiswa(QtWidgets.QMainWindow):
    def __init__(self):
        super(FormSiswa, self).__init__()
        uic.loadUi("formSiswa.ui", self)

        # Instance CRUD
        self.db = CrudSiswa()

        # Tombol
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnUbah.clicked.connect(self.ubah_data)
        self.btnHapus.clicked.connect(self.hapus_data)

        # Klik tabel
        self.tableSiswa.cellClicked.connect(self.isi_form)

        # Tampilkan data awal
        self.tampil_data()

    def tampil_data(self):
        data = self.db.tampilkan_semua()
        self.tableSiswa.setRowCount(0)
        for row_number, row_data in enumerate(data):
            self.tableSiswa.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.tableSiswa.setItem(row_number, column_number, QtWidgets.QTableWidgetItem(str(data)))

    def simpan_data(self):
        nis = self.txtNIS.text()
        nama = self.txtNama.text()
        alamat = self.txtAlamat.text()
        wali = self.cmbWali.currentText()

        if nis == "" or nama == "":
            QtWidgets.QMessageBox.warning(self, "Peringatan", "NIS dan Nama wajib diisi!")
            return

        self.db.tambah_siswa(nis, nama, alamat, wali)
        self.tampil_data()
        QtWidgets.QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
        self.bersihkan_form()

    def ubah_data(self):
        id_siswa = self.txtIDSiswa.text()
        nis = self.txtNIS.text()
        nama = self.txtNama.text()
        alamat = self.txtAlamat.text()
        wali = self.cmbWali.currentText()

        if id_siswa == "":
            QtWidgets.QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin diubah!")
            return

        self.db.ubah_siswa(id_siswa, nis, nama, alamat, wali)
        self.tampil_data()
        QtWidgets.QMessageBox.information(self, "Sukses", "Data berhasil diubah!")
        self.bersihkan_form()

    def hapus_data(self):
        id_siswa = self.txtIDSiswa.text()
        if id_siswa == "":
            QtWidgets.QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        self.db.hapus_siswa(id_siswa)
        self.tampil_data()
        QtWidgets.QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
        self.bersihkan_form()

    def isi_form(self, row):
        self.txtIDSiswa.setText(self.tableSiswa.item(row, 0).text())
        self.txtNIS.setText(self.tableSiswa.item(row, 1).text())
        self.txtNama.setText(self.tableSiswa.item(row, 2).text())
        self.txtAlamat.setText(self.tableSiswa.item(row, 3).text())
        self.cmbWali.setCurrentText(self.tableSiswa.item(row, 4).text())

    def bersihkan_form(self):
        self.txtIDSiswa.clear()
        self.txtNIS.clear()
        self.txtNama.clear()
        self.txtAlamat.clear()
        self.cmbWali.setCurrentIndex(0)

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = FormSiswa()
    window.show()
    sys.exit(app.exec_())
