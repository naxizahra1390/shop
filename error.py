from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Error(object):    
    def __init__(self , msg = "There is an Error" , title = "Error Message",  code = ""):
        self.msg = msg 
        self.title = title
        self.code = code 

    def mySignals(self):
            self.pushButton.clicked.connect(self.On_Ok)
            self.pushButton_2.clicked.connect(self.On_cancel)

    def On_Ok (self) :
        self.dialog.accept()

    def On_cancel(self):
        self.dialog.reject()


    def setupUi(self, Dialog):
        self.dialog = Dialog
        Dialog.setObjectName("Dialog")
        Dialog.resize(400, 276)
        self.label_server = QtWidgets.QLabel(Dialog)
        self.label_server.setGeometry(QtCore.QRect(40, 20, 311, 41))
        font = QtGui.QFont()
        font.setFamily("MS UI Gothic")
        font.setPointSize(16)
        self.label_server.setFont(font)
        self.label_server.setObjectName("label_server")
        self.label_code = QtWidgets.QLabel(Dialog)
        self.label_code.setGeometry(QtCore.QRect(70, 60, 241, 71))
        font = QtGui.QFont()
        font.setFamily("Rockwell")
        font.setPointSize(48)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)
        self.label_code.setFont(font)
        self.label_code.setObjectName("label_code")
        self.label_errormsg = QtWidgets.QLabel(Dialog)
        self.label_errormsg.setGeometry(QtCore.QRect(20, 140, 361, 81))
        font = QtGui.QFont()
        font.setFamily("Urdu Typesetting")
        font.setPointSize(14)
        font.setBold(False)
        font.setWeight(50)
        self.label_errormsg.setFont(font)
        self.label_errormsg.setObjectName("label_errormsg")
        self.pushButton = QtWidgets.QPushButton(Dialog)
        self.pushButton.setGeometry(QtCore.QRect(210, 230, 75, 23))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Dialog)
        self.pushButton_2.setGeometry(QtCore.QRect(310, 230, 75, 23))
        self.pushButton_2.setObjectName("pushButton_2")
        self.mySignals()
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.label_server.setText(_translate("Dialog", self.title))
        self.label_code.setText(_translate("Dialog", self.code))
        self.label_errormsg.setText(_translate("Dialog", self.msg))
        self.pushButton.setText(_translate("Dialog", "Ok"))
        self.pushButton_2.setText(_translate("Dialog", "Cancel"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Error()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
