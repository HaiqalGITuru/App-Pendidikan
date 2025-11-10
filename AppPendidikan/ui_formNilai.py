# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formNilai.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QTextEdit, QWidget)

class Ui_formNilai(object):
    def setupUi(self, formNilai):
        if not formNilai.objectName():
            formNilai.setObjectName(u"formNilai")
        formNilai.resize(419, 470)
        self.label = QLabel(formNilai)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 40, 51, 21))
        self.label_2 = QLabel(formNilai)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 70, 51, 20))
        self.label_3 = QLabel(formNilai)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 100, 51, 21))
        self.label_4 = QLabel(formNilai)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 130, 61, 21))
        self.label_5 = QLabel(formNilai)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(60, 160, 51, 21))
        self.label_6 = QLabel(formNilai)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(60, 190, 51, 21))
        self.label_7 = QLabel(formNilai)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(60, 220, 51, 21))
        self.cmbIDGuru = QComboBox(formNilai)
        self.cmbIDGuru.setObjectName(u"cmbIDGuru")
        self.cmbIDGuru.setGeometry(QRect(130, 40, 201, 22))
        self.cmbKodeKelas = QComboBox(formNilai)
        self.cmbKodeKelas.setObjectName(u"cmbKodeKelas")
        self.cmbKodeKelas.setGeometry(QRect(130, 70, 201, 22))
        self.cmbIDSiswa = QComboBox(formNilai)
        self.cmbIDSiswa.setObjectName(u"cmbIDSiswa")
        self.cmbIDSiswa.setGeometry(QRect(130, 100, 201, 22))
        self.editNilaiLatihan = QLineEdit(formNilai)
        self.editNilaiLatihan.setObjectName(u"editNilaiLatihan")
        self.editNilaiLatihan.setGeometry(QRect(130, 130, 201, 20))
        self.editNilaiUAS = QLineEdit(formNilai)
        self.editNilaiUAS.setObjectName(u"editNilaiUAS")
        self.editNilaiUAS.setGeometry(QRect(130, 160, 201, 20))
        self.editNilaiAkhir = QLineEdit(formNilai)
        self.editNilaiAkhir.setObjectName(u"editNilaiAkhir")
        self.editNilaiAkhir.setGeometry(QRect(130, 190, 201, 20))
        self.txtKeterangan = QTextEdit(formNilai)
        self.txtKeterangan.setObjectName(u"txtKeterangan")
        self.txtKeterangan.setGeometry(QRect(130, 220, 201, 64))
        self.btnSimpan = QPushButton(formNilai)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(70, 300, 80, 18))
        self.btnUbah = QPushButton(formNilai)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(160, 300, 80, 18))
        self.btnHapus = QPushButton(formNilai)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(250, 300, 80, 18))
        self.tableNilai = QTableWidget(formNilai)
        if (self.tableNilai.columnCount() < 7):
            self.tableNilai.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableNilai.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tableNilai.setObjectName(u"tableNilai")
        self.tableNilai.setGeometry(QRect(10, 330, 401, 131))

        self.retranslateUi(formNilai)

        QMetaObject.connectSlotsByName(formNilai)
    # setupUi

    def retranslateUi(self, formNilai):
        formNilai.setWindowTitle(QCoreApplication.translate("formNilai", u"Form", None))
        self.label.setText(QCoreApplication.translate("formNilai", u"ID Guru", None))
        self.label_2.setText(QCoreApplication.translate("formNilai", u"Kode Kelas", None))
        self.label_3.setText(QCoreApplication.translate("formNilai", u"ID Siswa", None))
        self.label_4.setText(QCoreApplication.translate("formNilai", u"Nilai Latihan", None))
        self.label_5.setText(QCoreApplication.translate("formNilai", u"Nilai UAS", None))
        self.label_6.setText(QCoreApplication.translate("formNilai", u"Nilai Akhir", None))
        self.label_7.setText(QCoreApplication.translate("formNilai", u"Keterangan", None))
        self.btnSimpan.setText(QCoreApplication.translate("formNilai", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formNilai", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formNilai", u"Hapus", None))
        ___qtablewidgetitem = self.tableNilai.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formNilai", u"ID Guru", None));
        ___qtablewidgetitem1 = self.tableNilai.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formNilai", u"Kode Kelas", None));
        ___qtablewidgetitem2 = self.tableNilai.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formNilai", u"ID Siswa", None));
        ___qtablewidgetitem3 = self.tableNilai.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("formNilai", u"Nilai Latihan", None));
        ___qtablewidgetitem4 = self.tableNilai.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("formNilai", u"Nilai UAS", None));
        ___qtablewidgetitem5 = self.tableNilai.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("formNilai", u"Nilai Akhir", None));
        ___qtablewidgetitem6 = self.tableNilai.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("formNilai", u"Keterangan", None));
    # retranslateUi

