# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formMapel.ui'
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

class Ui_formMapel(object):
    def setupUi(self, formMapel):
        if not formMapel.objectName():
            formMapel.setObjectName(u"formMapel")
        formMapel.resize(432, 374)
        self.label = QLabel(formMapel)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 40, 71, 21))
        self.label_2 = QLabel(formMapel)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 70, 81, 21))
        self.label_3 = QLabel(formMapel)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 100, 51, 21))
        self.editIDMapel = QLineEdit(formMapel)
        self.editIDMapel.setObjectName(u"editIDMapel")
        self.editIDMapel.setGeometry(QRect(130, 40, 221, 20))
        self.editNamaMapel = QLineEdit(formMapel)
        self.editNamaMapel.setObjectName(u"editNamaMapel")
        self.editNamaMapel.setGeometry(QRect(130, 70, 221, 20))
        self.cmbKodeGuru = QComboBox(formMapel)
        self.cmbKodeGuru.setObjectName(u"cmbKodeGuru")
        self.cmbKodeGuru.setGeometry(QRect(130, 100, 221, 22))
        self.btnSimpan = QPushButton(formMapel)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(70, 140, 80, 18))
        self.btnUbah = QPushButton(formMapel)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(160, 140, 80, 18))
        self.btnHapus = QPushButton(formMapel)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(250, 140, 80, 18))
        self.tableMapel = QTableWidget(formMapel)
        if (self.tableMapel.columnCount() < 3):
            self.tableMapel.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableMapel.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableMapel.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableMapel.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableMapel.setObjectName(u"tableMapel")
        self.tableMapel.setGeometry(QRect(10, 170, 411, 192))
        self.tableMapel.horizontalHeader().setDefaultSectionSize(137)

        self.retranslateUi(formMapel)

        QMetaObject.connectSlotsByName(formMapel)
    # setupUi

    def retranslateUi(self, formMapel):
        formMapel.setWindowTitle(QCoreApplication.translate("formMapel", u"Form", None))
        self.label.setText(QCoreApplication.translate("formMapel", u"ID Mapel", None))
        self.label_2.setText(QCoreApplication.translate("formMapel", u"Nama Mapel", None))
        self.label_3.setText(QCoreApplication.translate("formMapel", u"Kode Guru", None))
        self.btnSimpan.setText(QCoreApplication.translate("formMapel", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formMapel", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formMapel", u"Hapus", None))
        ___qtablewidgetitem = self.tableMapel.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formMapel", u"ID Mapel", None));
        ___qtablewidgetitem1 = self.tableMapel.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formMapel", u"Nama Mapel", None));
        ___qtablewidgetitem2 = self.tableMapel.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("formMapel", u"Kode Guru", None));
    # retranslateUi

