# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(426, 399)
        self.actionForm_Nilai = QAction(Main)
        self.actionForm_Nilai.setObjectName(u"actionForm_Nilai")
        self.actionForm_Sisa = QAction(Main)
        self.actionForm_Sisa.setObjectName(u"actionForm_Sisa")
        self.actionForm_Jadwal = QAction(Main)
        self.actionForm_Jadwal.setObjectName(u"actionForm_Jadwal")
        self.actionForm_Mapel = QAction(Main)
        self.actionForm_Mapel.setObjectName(u"actionForm_Mapel")
        self.actionForm_Kelas = QAction(Main)
        self.actionForm_Kelas.setObjectName(u"actionForm_Kelas")
        self.actionForm_Guru = QAction(Main)
        self.actionForm_Guru.setObjectName(u"actionForm_Guru")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 426, 17))
        self.menuForm_Pendidikan = QMenu(self.menubar)
        self.menuForm_Pendidikan.setObjectName(u"menuForm_Pendidikan")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuForm_Pendidikan.menuAction())
        self.menuForm_Pendidikan.addAction(self.actionForm_Nilai)
        self.menuForm_Pendidikan.addAction(self.actionForm_Sisa)
        self.menuForm_Pendidikan.addAction(self.actionForm_Jadwal)
        self.menuForm_Pendidikan.addAction(self.actionForm_Mapel)
        self.menuForm_Pendidikan.addAction(self.actionForm_Kelas)
        self.menuForm_Pendidikan.addAction(self.actionForm_Guru)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionForm_Nilai.setText(QCoreApplication.translate("Main", u"Form Nilai", None))
        self.actionForm_Sisa.setText(QCoreApplication.translate("Main", u"Form Siswa", None))
        self.actionForm_Jadwal.setText(QCoreApplication.translate("Main", u"Form Jadwal", None))
        self.actionForm_Mapel.setText(QCoreApplication.translate("Main", u"Form Mapel", None))
        self.actionForm_Kelas.setText(QCoreApplication.translate("Main", u"Form Kelas", None))
        self.actionForm_Guru.setText(QCoreApplication.translate("Main", u"Form Guru", None))
        self.menuForm_Pendidikan.setTitle(QCoreApplication.translate("Main", u"Form Pendidikan", None))
    # retranslateUi

