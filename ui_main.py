# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kungurova.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QMainWindow, QMenuBar, QPushButton, QRadioButton,
    QSizePolicy, QSpacerItem, QSpinBox, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(850, 640)
        MainWindow.setStyleSheet(u"QMainWindow, QWidget#centralwidget {\n"
"background-color: #2b2b2b;\n"
"}\n"
"QLabel, QRadioButton, QGroupBox {\n"
"color: #8be9fd;\n"
"font-weight: bold;\n"
"font-size: 11pt;\n"
"}\n"
"QGroupBox {\n"
"border: 1px solid #f8f8f2;\n"
"margin-top: 10px;\n"
"}\n"
"QGroupBox::title {\n"
"subcontrol-origin: margin;\n"
"left: 8px;\n"
"}\n"
"QSpinBox {\n"
"background-color: #2b2b2b;\n"
"color: #8be9fd;\n"
"font-weight: bold;\n"
"border: 1px solid #6272a4;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupState = QGroupBox(self.centralwidget)
        self.groupState.setObjectName(u"groupState")
        self.verticalLayout_2 = QVBoxLayout(self.groupState)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.lblTank = QLabel(self.groupState)
        self.lblTank.setObjectName(u"lblTank")

        self.verticalLayout_2.addWidget(self.lblTank)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lblPump = QLabel(self.groupState)
        self.lblPump.setObjectName(u"lblPump")
        self.lblPump.setMinimumSize(QSize(120, 0))

        self.horizontalLayout.addWidget(self.lblPump)

        self.lblPumpLed = QLabel(self.groupState)
        self.lblPumpLed.setObjectName(u"lblPumpLed")
        self.lblPumpLed.setMinimumSize(QSize(30, 30))
        self.lblPumpLed.setMaximumSize(QSize(30, 30))
        self.lblPumpLed.setStyleSheet(u"background-color: #44475a;\n"
"border: 2px solid #ff79c6;\n"
"border-radius: 15px;")

        self.horizontalLayout.addWidget(self.lblPumpLed)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.verticalSpacer = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.groupMode = QGroupBox(self.groupState)
        self.groupMode.setObjectName(u"groupMode")
        self.verticalLayout_3 = QVBoxLayout(self.groupMode)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.rbAuto = QRadioButton(self.groupMode)
        self.rbAuto.setObjectName(u"rbAuto")
        self.rbAuto.setChecked(True)

        self.verticalLayout_3.addWidget(self.rbAuto)

        self.rbManual = QRadioButton(self.groupMode)
        self.rbManual.setObjectName(u"rbManual")

        self.verticalLayout_3.addWidget(self.rbManual)

        self.verticalSpacer_2 = QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_2)


        self.verticalLayout_2.addWidget(self.groupMode)

        self.lblTime = QLabel(self.groupState)
        self.lblTime.setObjectName(u"lblTime")

        self.verticalLayout_2.addWidget(self.lblTime)

        self.spinTime = QSpinBox(self.groupState)
        self.spinTime.setObjectName(u"spinTime")
        self.spinTime.setMaximum(60)

        self.verticalLayout_2.addWidget(self.spinTime)


        self.verticalLayout.addWidget(self.groupState)

        self.btnStart = QPushButton(self.centralwidget)
        self.btnStart.setObjectName(u"btnStart")
        self.btnStart.setStyleSheet(u"background-color: #2b2b2b;\n"
"color: #50fa7b;\n"
"border: 2px solid #50fa7b;\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font-weight: bold;\n"
"font-size: 11pt;")

        self.verticalLayout.addWidget(self.btnStart)

        self.btnStop = QPushButton(self.centralwidget)
        self.btnStop.setObjectName(u"btnStop")
        self.btnStop.setStyleSheet(u"background-color: #2b2b2b;\n"
"color: #50fa7b;\n"
"border: 2px solid #ff5555;\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font-weight: bold;\n"
"font-size: 11pt;")

        self.verticalLayout.addWidget(self.btnStop)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 850, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.groupState.setTitle(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u0441\u0438\u0441\u0442\u0435\u043c\u044b", None))
        self.lblTank.setText(QCoreApplication.translate("MainWindow", u"\u0415\u043c\u043a\u043e\u0441\u0442\u044c: \u043d\u0435\u0442", None))
        self.lblPump.setText(QCoreApplication.translate("MainWindow", u"  \u041d\u0430\u0441\u043e\u0441", None))
        self.lblPumpLed.setText("")
        self.groupMode.setTitle(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0436\u0438\u043c \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.rbAuto.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439", None))
        self.rbManual.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439", None))
        self.lblTime.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0440\u0435\u043c\u044f (\u0441\u0435\u043a):", None))
        self.btnStart.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0447\u0430\u0442\u044c \u0441\u0431\u043e\u0440", None))
        self.btnStop.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043a\u043e\u043d\u0447\u0438\u0442\u044c \u0441\u0431\u043e\u0440", None))
    # retranslateUi

