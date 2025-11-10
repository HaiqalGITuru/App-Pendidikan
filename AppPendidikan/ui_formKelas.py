# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formKelas.ui'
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
    QTableWidgetItem, QWidget)

class Ui_formKelas(object):
    def setupUi(self, formKelas):
        if not formKelas.objectName():
            formKelas.setObjectName(u"formKelas")
        formKelas.resize(425, 356)
        self.label = QLabel(formKelas)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 30, 71, 21))
        self.label_2 = QLabel(formKelas)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 60, 81, 21))
        self.label_3 = QLabel(formKelas)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 92, 37, 20))
        self.label_4 = QLabel(formKelas)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 120, 71, 21))
        self.editKodeKelas = QLineEdit(formKelas)
        self.editKodeKelas.setObjectName(u"editKodeKelas")
        self.editKodeKelas.setGeometry(QRect(130, 30, 211, 20))
        self.editNamaKelas = QLineEdit(formKelas)
        self.editNamaKelas.setObjectName(u"editNamaKelas")
        self.editNamaKelas.setGeometry(QRect(130, 60, 211, 20))
        self.cmbIDGuru = QComboBox(formKelas)
        self.cmbIDGuru.setObjectName(u"cmbIDGuru")
        self.cmbIDGuru.setGeometry(QRect(130, 90, 211, 22))
        self.cmbIDSiswa = QComboBox(formKelas)
        self.cmbIDSiswa.setObjectName(u"cmbIDSiswa")
        self.cmbIDSiswa.setGeometry(QRect(130, 120, 211, 22))
        self.btnSimpan = QPushButton(formKelas)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(80, 160, 80, 18))
        self.btnUbah = QPushButton(formKelas)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(170, 160, 80, 18))
        self.btnHapus = QPushButton(formKelas)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(260, 160, 80, 18))
        self.tableWidget = QTableWidget(formKelas)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 190, 401, 151))
        self.tableWidget.horizontalHeader().setDefaultSectionSize(100)

        self.retranslateUi(formKelas)

        QMetaObject.connectSlotsByName(formKelas)
    # setupUi

    def retranslateUi(self, formKelas):
        formKelas.setWindowTitle(QCoreApplication.translate("formKelas", u"Form", None))
        self.label.setText(QCoreApplication.translate("formKelas", u"Kode Kelas", None))
        self.label_2.setText(QCoreApplication.translate("formKelas", u"Nama Kelas", None))
        self.label_3.setText(QCoreApplication.translate("formKelas", u"ID Guru", None))
        self.label_4.setText(QCoreApplication.translate("formKelas", u"ID Siswa", None))
        self.btnSimpan.setText(QCoreApplication.translate("formKelas", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formKelas", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formKelas", u"Hapus", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formKelas", u"Kode Kelas", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formKelas", u"Nama Kelas", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formKelas", u"ID Guru", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("formKelas", u"ID Siswa", None));
    # retranslateUi

