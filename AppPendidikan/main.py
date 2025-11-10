import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile


# Fungsi untuk memuat file .ui
def load_ui(file_name):
    loader = QUiLoader()
    ui_file = QFile(file_name)
    ui_file.open(QFile.ReadOnly)
    window = loader.load(ui_file)
    ui_file.close()
    return window


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Muat form utama
        self.ui = load_ui("form.ui")

        # Terapkan semua komponen dari form.ui
        self.setCentralWidget(self.ui.centralwidget)
        self.setMenuBar(self.ui.menubar)
        self.setStatusBar(self.ui.statusbar)

        # Hubungkan menu ke fungsi masing-masing
        self.ui.actionForm_Sisa.triggered.connect(self.open_form_siswa)
        self.ui.actionForm_Nilai.triggered.connect(self.open_form_nilai)
        self.ui.actionForm_Mapel.triggered.connect(self.open_form_mapel)
        self.ui.actionForm_Guru.triggered.connect(self.open_form_guru)
        self.ui.actionForm_Kelas.triggered.connect(self.open_form_kelas)
        self.ui.actionForm_Jadwal.triggered.connect(self.open_form_jadwal)

        # Tampilkan jendela utama
        self.show()

    # ---- FUNGSI PEMBUKA FORM ----
    def open_form_siswa(self):
        self.form_siswa = load_ui("formSiswa.ui")
        self.form_siswa.show()

    def open_form_nilai(self):
        self.form_nilai = load_ui("formNilai.ui")
        self.form_nilai.show()

    def open_form_mapel(self):
        self.form_mapel = load_ui("formMapel.ui")
        self.form_mapel.show()

    def open_form_guru(self):
        self.form_guru = load_ui("formGuru.ui")
        self.form_guru.show()

    def open_form_kelas(self):
        self.form_kelas = load_ui("formKelas.ui")
        self.form_kelas.show()

    def open_form_jadwal(self):
        self.form_jadwal = load_ui("formJadwal.ui")
        self.form_jadwal.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
