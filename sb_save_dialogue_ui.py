# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sb_save_dialogue.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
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
from PySide6.QtWidgets import (QApplication, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(382, 94)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.i_sbname = QLineEdit(self.centralwidget)
        self.i_sbname.setObjectName(u"i_sbname")
        self.i_sbname.setGeometry(QRect(11, 10, 360, 22))
        self.i_sbname.setStyleSheet(u"font: 9pt \"Helvetica\";")
        self.b_cancel = QPushButton(self.centralwidget)
        self.b_cancel.setObjectName(u"b_cancel")
        self.b_cancel.setGeometry(QRect(20, 50, 151, 24))
        self.b_cancel.setStyleSheet(u"font: 700 12pt \"Helvetica\"; color: rgb(255, 255, 255);\n"
"")
        self.b_save = QPushButton(self.centralwidget)
        self.b_save.setObjectName(u"b_save")
        self.b_save.setGeometry(QRect(200, 50, 161, 24))
        self.b_save.setStyleSheet(u"font: 700 12pt \"Helvetica\"; color: rgb(255, 255, 255);\n"
"")
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.i_sbname.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Soundboard Name", None))
        self.b_cancel.setText(QCoreApplication.translate("MainWindow", u"Cancel", None))
        self.b_save.setText(QCoreApplication.translate("MainWindow", u"Save", None))
    # retranslateUi

