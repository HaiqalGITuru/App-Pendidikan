# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formGuru.ui'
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_formGuru(object):
    def setupUi(self, formGuru):
        if not formGuru.objectName():
            formGuru.setObjectName(u"formGuru")
        formGuru.resize(425, 415)
        self.label = QLabel(formGuru)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 30, 61, 21))
        self.label_2 = QLabel(formGuru)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 60, 71, 21))
        self.label_3 = QLabel(formGuru)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 90, 61, 21))
        self.label_4 = QLabel(formGuru)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 120, 81, 21))
        self.editIdGuru = QLineEdit(formGuru)
        self.editIdGuru.setObjectName(u"editIdGuru")
        self.editIdGuru.setGeometry(QRect(150, 30, 211, 20))
        self.editNamaGuru = QLineEdit(formGuru)
        self.editNamaGuru.setObjectName(u"editNamaGuru")
        self.editNamaGuru.setGeometry(QRect(150, 60, 211, 20))
        self.editAlamatGuru = QLineEdit(formGuru)
        self.editAlamatGuru.setObjectName(u"editAlamatGuru")
        self.editAlamatGuru.setGeometry(QRect(150, 90, 211, 20))
        self.editNIP = QLineEdit(formGuru)
        self.editNIP.setObjectName(u"editNIP")
        self.editNIP.setGeometry(QRect(150, 120, 211, 20))
        self.btnSimpan = QPushButton(formGuru)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(80, 160, 80, 18))
        self.btnUbah = QPushButton(formGuru)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(170, 160, 80, 18))
        self.btnHapus = QPushButton(formGuru)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(260, 160, 80, 18))
        self.tableGuru = QTableWidget(formGuru)
        if (self.tableGuru.columnCount() < 4):
            self.tableGuru.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableGuru.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableGuru.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableGuru.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableGuru.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableGuru.setObjectName(u"tableGuru")
        self.tableGuru.setGeometry(QRect(20, 190, 391, 211))
        self.tableGuru.horizontalHeader().setDefaultSectionSize(98)

        self.retranslateUi(formGuru)

        QMetaObject.connectSlotsByName(formGuru)
    # setupUi

    def retranslateUi(self, formGuru):
        formGuru.setWindowTitle(QCoreApplication.translate("formGuru", u"Form", None))
        self.label.setText(QCoreApplication.translate("formGuru", u"ID Guru", None))
        self.label_2.setText(QCoreApplication.translate("formGuru", u"Nama Guru", None))
        self.label_3.setText(QCoreApplication.translate("formGuru", u"Alamat Guru", None))
        self.label_4.setText(QCoreApplication.translate("formGuru", u"NIP", None))
        self.btnSimpan.setText(QCoreApplication.translate("formGuru", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formGuru", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formGuru", u"Hapus", None))
        ___qtablewidgetitem = self.tableGuru.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formGuru", u"ID Guru", None));
        ___qtablewidgetitem1 = self.tableGuru.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formGuru", u"Nama Guru", None));
        ___qtablewidgetitem2 = self.tableGuru.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formGuru", u"Alamat Guru", None));
        ___qtablewidgetitem3 = self.tableGuru.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("formGuru", u"NIP", None));
    # retranslateUi

