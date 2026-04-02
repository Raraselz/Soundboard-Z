# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sb_edit_dialogue copy.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QStatusBar, QTextEdit,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(382, 170)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 10, 361, 16))
        self.label.setStyleSheet(u"font: 700 12pt \"Helvetica\"; color: rgb(255, 255, 255);")
        self.label.setAlignment(Qt.AlignCenter)
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(10, 60, 361, 16))
        self.label_2.setStyleSheet(u"font: 700 12pt \"Helvetica\"; color: rgb(255, 255, 255);")
        self.label_2.setAlignment(Qt.AlignCenter)
        self.l_fileaddress = QLineEdit(self.centralwidget)
        self.l_fileaddress.setObjectName(u"l_fileaddress")
        self.l_fileaddress.setGeometry(QRect(10, 80, 330, 22))
        self.l_fileaddress.setStyleSheet(u"font: 9pt \"Helvetica\";")
        self.b_filedialog = QPushButton(self.centralwidget)
        self.b_filedialog.setObjectName(u"b_filedialog")
        self.b_filedialog.setGeometry(QRect(340, 80, 31, 22))
        self.b_done = QPushButton(self.centralwidget)
        self.b_done.setObjectName(u"b_done")
        self.b_done.setGeometry(QRect(84, 120, 211, 24))
        self.b_done.setStyleSheet(u"font: 700 12pt \"Helvetica\"; color: rgb(255, 255, 255);\n"
"")
        self.l_displaytitle = QTextEdit(self.centralwidget)
        self.l_displaytitle.setObjectName(u"l_displaytitle")
        self.l_displaytitle.setGeometry(QRect(10, 30, 361, 21))
        self.l_displaytitle.setStyleSheet(u"font: 9pt \"Helvetica\";")
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Display Title", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"File Address", None))
        self.b_filedialog.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.b_done.setText(QCoreApplication.translate("MainWindow", u"DONE", None))
        self.l_displaytitle.setPlaceholderText(QCoreApplication.translate("MainWindow", u"You may use line breaks", None))
    # retranslateUi

