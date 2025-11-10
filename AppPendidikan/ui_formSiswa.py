# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formSiswa.ui'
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

class Ui_formSiswa(object):
    def setupUi(self, formSiswa):
        if not formSiswa.objectName():
            formSiswa.setObjectName(u"formSiswa")
        formSiswa.resize(420, 445)
        self.label = QLabel(formSiswa)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 50, 61, 21))
        self.label_2 = QLabel(formSiswa)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 80, 71, 21))
        self.label_3 = QLabel(formSiswa)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 110, 71, 21))
        self.label_4 = QLabel(formSiswa)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 140, 61, 21))
        self.label_5 = QLabel(formSiswa)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(60, 170, 51, 21))
        self.editIdSiswa = QLineEdit(formSiswa)
        self.editIdSiswa.setObjectName(u"editIdSiswa")
        self.editIdSiswa.setGeometry(QRect(130, 50, 241, 20))
        self.editNISN = QLineEdit(formSiswa)
        self.editNISN.setObjectName(u"editNISN")
        self.editNISN.setGeometry(QRect(130, 80, 241, 20))
        self.editNamaSiswa = QLineEdit(formSiswa)
        self.editNamaSiswa.setObjectName(u"editNamaSiswa")
        self.editNamaSiswa.setGeometry(QRect(130, 110, 241, 20))
        self.editAlamat = QLineEdit(formSiswa)
        self.editAlamat.setObjectName(u"editAlamat")
        self.editAlamat.setGeometry(QRect(130, 140, 241, 20))
        self.cmbWaliMurid = QComboBox(formSiswa)
        self.cmbWaliMurid.setObjectName(u"cmbWaliMurid")
        self.cmbWaliMurid.setGeometry(QRect(130, 170, 241, 22))
        self.btnSimpan = QPushButton(formSiswa)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(90, 210, 80, 18))
        self.btnUbah = QPushButton(formSiswa)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(180, 210, 80, 18))
        self.btnHapus = QPushButton(formSiswa)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(270, 210, 80, 18))
        self.tableSiswa = QTableWidget(formSiswa)
        if (self.tableSiswa.columnCount() < 5):
            self.tableSiswa.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableSiswa.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableSiswa.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableSiswa.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableSiswa.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableSiswa.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableSiswa.setObjectName(u"tableSiswa")
        self.tableSiswa.setGeometry(QRect(10, 250, 401, 181))
        self.tableSiswa.horizontalHeader().setDefaultSectionSize(80)

        self.retranslateUi(formSiswa)

        QMetaObject.connectSlotsByName(formSiswa)
    # setupUi

    def retranslateUi(self, formSiswa):
        formSiswa.setWindowTitle(QCoreApplication.translate("formSiswa", u"Form", None))
        self.label.setText(QCoreApplication.translate("formSiswa", u"ID Siswa", None))
        self.label_2.setText(QCoreApplication.translate("formSiswa", u"NISN", None))
        self.label_3.setText(QCoreApplication.translate("formSiswa", u"Nama Siswa", None))
        self.label_4.setText(QCoreApplication.translate("formSiswa", u"Alamat", None))
        self.label_5.setText(QCoreApplication.translate("formSiswa", u"Wali Murid", None))
        self.btnSimpan.setText(QCoreApplication.translate("formSiswa", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formSiswa", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formSiswa", u"Hapus", None))
        ___qtablewidgetitem = self.tableSiswa.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formSiswa", u"ID Siswa", None));
        ___qtablewidgetitem1 = self.tableSiswa.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formSiswa", u"NISN", None));
        ___qtablewidgetitem2 = self.tableSiswa.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formSiswa", u"Nama Siswa", None));
        ___qtablewidgetitem3 = self.tableSiswa.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("formSiswa", u"Alamat", None));
        ___qtablewidgetitem4 = self.tableSiswa.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("formSiswa", u"Wali Siswa", None));
    # retranslateUi

