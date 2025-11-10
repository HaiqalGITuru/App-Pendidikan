# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formWaliMurid.ui'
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

class Ui_formWalikelas(object):
    def setupUi(self, formWalikelas):
        if not formWalikelas.objectName():
            formWalikelas.setObjectName(u"formWalikelas")
        formWalikelas.resize(431, 345)
        self.label = QLabel(formWalikelas)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(90, 50, 71, 21))
        self.label_2 = QLabel(formWalikelas)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(90, 80, 71, 20))
        self.editIDWaliMurid = QLineEdit(formWalikelas)
        self.editIDWaliMurid.setObjectName(u"editIDWaliMurid")
        self.editIDWaliMurid.setGeometry(QRect(180, 50, 113, 20))
        self.editNamaWaliMurid = QLineEdit(formWalikelas)
        self.editNamaWaliMurid.setObjectName(u"editNamaWaliMurid")
        self.editNamaWaliMurid.setGeometry(QRect(180, 80, 113, 20))
        self.btnSimpan = QPushButton(formWalikelas)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(80, 120, 80, 18))
        self.btnUbah = QPushButton(formWalikelas)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(170, 120, 80, 18))
        self.btnHapus = QPushButton(formWalikelas)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(260, 120, 80, 18))
        self.tableWaliMurid = QTableWidget(formWalikelas)
        if (self.tableWaliMurid.columnCount() < 2):
            self.tableWaliMurid.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWaliMurid.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWaliMurid.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tableWaliMurid.setObjectName(u"tableWaliMurid")
        self.tableWaliMurid.setGeometry(QRect(10, 150, 411, 181))
        self.tableWaliMurid.horizontalHeader().setDefaultSectionSize(205)

        self.retranslateUi(formWalikelas)

        QMetaObject.connectSlotsByName(formWalikelas)
    # setupUi

    def retranslateUi(self, formWalikelas):
        formWalikelas.setWindowTitle(QCoreApplication.translate("formWalikelas", u"Form", None))
        self.label.setText(QCoreApplication.translate("formWalikelas", u"ID Wali Murid", None))
        self.label_2.setText(QCoreApplication.translate("formWalikelas", u"Nama Wali Murid", None))
        self.btnSimpan.setText(QCoreApplication.translate("formWalikelas", u"SImpan", None))
        self.btnUbah.setText(QCoreApplication.translate("formWalikelas", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("formWalikelas", u"Hapus", None))
        ___qtablewidgetitem = self.tableWaliMurid.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("formWalikelas", u"ID Wali Murid", None));
        ___qtablewidgetitem1 = self.tableWaliMurid.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("formWalikelas", u"Nama Wali Murid", None));
    # retranslateUi

