import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QMessageBox, QTableWidgetItem, QTableWidget
)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
import crud_guru


def load_ui(file_name):
    loader = QUiLoader()
    ui_file = QFile(file_name)
    ui_file.open(QFile.ReadOnly)
    window = loader.load(ui_file)
    ui_file.close()
    return window


class FormGuru(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = load_ui("formGuru.ui")

        # Ambil referensi tombol dan tabel (pastikan objectName sesuai di .ui)
        self.btn_simpan = self.ui.findChild(QWidget, "pushButton")
        self.btn_ubah = self.ui.findChild(QWidget, "pushButton_2")
        self.btn_hapus = self.ui.findChild(QWidget, "pushButton_3")
        self.table = self.ui.findChild(QTableWidget, "tableWidget")

        # Hubungkan tombol ke fungsi
        self.btn_simpan.clicked.connect(self.simpan_data)
        self.btn_ubah.clicked.connect(self.ubah_data)
        self.btn_hapus.clicked.connect(self.hapus_data)

        # Tampilkan data awal
        self.load_data()

        self.ui.show()

    def load_data(self):
        data = crud_guru.fetch_all()
        self.table.setRowCount(len(data))
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID Guru", "Nama Guru", "Alamat Guru", "NIP"])

        for row_index, row_data in enumerate(data):
            for col_index, value in enumerate(row_data):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))

    def simpan_data(self):
        id_guru = self.ui.findChild(QWidget, "lineEdit").text()
        nama_guru = self.ui.findChild(QWidget, "lineEdit_2").text()
        alamat_guru = self.ui.findChild(QWidget, "lineEdit_3").text()
        nip = self.ui.findChild(QWidget, "lineEdit_4").text()

        if id_guru and nama_guru:
            try:
                crud_guru.insert_guru(id_guru, nama_guru, alamat_guru, nip)
                QMessageBox.information(self, "Sukses", "Data guru berhasil disimpan.")
                self.load_data()
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Gagal menyimpan data: {e}")
        else:
            QMessageBox.warning(self, "Peringatan", "ID Guru dan Nama Guru wajib diisi.")

    def ubah_data(self):
        id_guru = self.ui.findChild(QWidget, "lineEdit").text()
        nama_guru = self.ui.findChild(QWidget, "lineEdit_2").text()
        alamat_guru = self.ui.findChild(QWidget, "lineEdit_3").text()
        nip = self.ui.findChild(QWidget, "lineEdit_4").text()

        if id_guru:
            crud_guru.update_guru(id_guru, nama_guru, alamat_guru, nip)
            QMessageBox.information(self, "Sukses", "Data guru berhasil diubah.")
            self.load_data()
        else:
            QMessageBox.warning(self, "Peringatan", "Pilih data guru yang akan diubah.")

    def hapus_data(self):
        id_guru = self.ui.findChild(QWidget, "lineEdit").text()
        if id_guru:
            crud_guru.delete_guru(id_guru)
            QMessageBox.information(self, "Sukses", "Data guru berhasil dihapus.")
            self.load_data()
        else:
            QMessageBox.warning(self, "Peringatan", "Masukkan ID Guru yang ingin dihapus.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormGuru()
    sys.exit(app.exec())
