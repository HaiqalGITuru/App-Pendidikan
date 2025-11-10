# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formJadwal.ui'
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
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QTimeEdit, QWidget)

class Ui_formJadwal(object):
    def setupUi(self, formJadwal):
        if not formJadwal.objectName():
            formJadwal.setObjectName(u"formJadwal")
        formJadwal.resize(420, 441)
        self.label = QLabel(formJadwal)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(70, 40, 71, 20))
        self.label_2 = QLabel(formJadwal)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 70, 61, 21))
        self.label_3 = QLabel(formJadwal)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(70, 100, 51, 20))
        self.label_4 = QLabel(formJadwal)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 130, 61, 20))
        self.label_5 = QLabel(formJadwal)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(70, 160, 61, 20))
        self.label_6 = QLabel(formJadwal)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(70, 190, 61, 20))
        self.cmbIDGuru = QComboBox(formJadwal)
        self.cmbIDGuru.setObjectName(u"cmbIDGuru")
        self.cmbIDGuru.setGeometry(QRect(130, 40, 181, 22))
        self.cmbIDMapel = QComboBox(formJadwal)
        self.cmbIDMapel.setObjectName(u"cmbIDMapel")
        self.cmbIDMapel.setGeometry(QRect(130, 70, 181, 22))
        self.cmbIDSiswa = QComboBox(formJadwal)
        self.cmbIDSiswa.setObjectName(u"cmbIDSiswa")
        self.cmbIDSiswa.setGeometry(QRect(130, 100, 181, 22))
        self.cmbKodeKelas = QComboBox(formJadwal)
        self.cmbKodeKelas.setObjectName(u"cmbKodeKelas")
        self.cmbKodeKelas.setGeometry(QRect(130, 130, 181, 22))
        self.timeJam = QTimeEdit(formJadwal)
        self.timeJam.setObjectName(u"timeJam")
        self.timeJam.setGeometry(QRect(130, 190, 101, 22))
        self.cmbHari = QComboBox(formJadwal)
        self.cmbHari.setObjectName(u"cmbHari")
        self.cmbHari.setGeometry(QRect(130, 160, 101, 22))
        self.btnSimpan = QPushButton(formJadwal)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(70, 230, 80, 18))
        self.btnUbah = QPushButton(formJadwal)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(160, 230, 80, 18))
        self.btnHapus = QPushButton(formJadwal)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(250, 230, 80, 18))
        self.tableJadwal = QTableWidget(formJadwal)
        if (self.tableJadwal.columnCount() < 6):
            self.tableJadwal.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableJadwal.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableJadwal.setObjectName(u"tableJadwal")
        self.tableJadwal.setGeometry(QRect(10, 260, 401, 171))

        self.retranslateUi(formJadwal)

        QMetaObject.connectSlotsByName(formJadwal)
    # setupUi

    def retranslateUi(self, formJadwal):
        formJadwal.setWindowTitle(QCoreApplication.translate("formJadwal", u"Form", None))
        self.label.setText(QCoreApplication.translate("formJadwal", u"ID Guru", None))
        self.label_2.setText(QCoreApplication.translate("formJadwal", u"ID Mapel", None))
        self.label_3.setText(QCoreApplication.translate("formJadwal", u"ID Siswa", None))
        self.label_4.setText(QCoreApplication.translate("formJadwal", u"Kode Kelas", None))
        self.label_5.setText(QCoreApplication.translate("formJadwal", u"Hari", None))
        self.label_6.setText(QCoreApplication.translate("formJadwal", u"Jam", None))
        self.btnSimpan.setText(QCoreApplication.translate("formJadwal", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formJadwal", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formJadwal", u"Hapus", None))
        ___qtablewidgetitem = self.tableJadwal.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formJadwal", u"ID Guru", None));
        ___qtablewidgetitem1 = self.tableJadwal.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formJadwal", u"ID Mapel", None));
        ___qtablewidgetitem2 = self.tableJadwal.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formJadwal", u"ID Siswa", None));
        ___qtablewidgetitem3 = self.tableJadwal.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("formJadwal", u"Kode Kelas", None));
        ___qtablewidgetitem4 = self.tableJadwal.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("formJadwal", u"Hari", None));
        ___qtablewidgetitem5 = self.tableJadwal.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("formJadwal", u"Jam", None));
    # retranslateUi

