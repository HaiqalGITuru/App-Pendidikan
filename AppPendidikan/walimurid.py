import sys
from PyQt5 import uic, QtWidgets
from crud_walimurid import CrudWaliMurid

qtcreator_file = "formWaliMurid.ui"
Ui_MainWindow, QtBaseClass = uic.loadUiType(qtcreator_file)

class FormWaliMurid(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(FormWaliMurid, self).__init__()
        self.setupUi(self)
        self.data = CrudWaliMurid()

        self.tampilData()

        # Tombol
        self.btnSimpan.clicked.connect(self.simpanData)
        self.btnUbah.clicked.connect(self.ubahData)
        self.btnHapus.clicked.connect(self.hapusData)
        self.tableWidget.cellClicked.connect(self.isiForm)

    def tampilData(self):
        result = self.data.tampil()
        self.tableWidget.setRowCount(0)
        for row_number, row_data in enumerate(result):
            self.tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.tableWidget.setItem(row_number, column_number, QtWidgets.QTableWidgetItem(str(data)))

    def simpanData(self):
        id_walimurid = self.txtIdWaliMurid.text()
        nama_walimurid = self.txtNamaWaliMurid.text()
        self.data.simpan(id_walimurid, nama_walimurid)
        self.tampilData()
        self.bersih()

    def ubahData(self):
        id_walimurid = self.txtIdWaliMurid.text()
        nama_walimurid = self.txtNamaWaliMurid.text()
        self.data.ubah(id_walimurid, nama_walimurid)
        self.tampilData()
        self.bersih()

    def hapusData(self):
        id_walimurid = self.txtIdWaliMurid.text()
        self.data.hapus(id_walimurid)
        self.tampilData()
        self.bersih()

    def isiForm(self, row, column):
        self.txtIdWaliMurid.setText(self.tableWidget.item(row, 0).text())
        self.txtNamaWaliMurid.setText(self.tableWidget.item(row, 1).text())

    def bersih(self):
        self.txtIdWaliMurid.clear()
        self.txtNamaWaliMurid.clear()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = FormWaliMurid()
    window.show()
    sys.exit(app.exec_())
