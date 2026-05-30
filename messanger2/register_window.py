from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtWidgets import *
import requests
import time
import messanger

import ui2
from datetime import *


class ExampleApp(QtWidgets.QMainWindow, ui2.Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.name = self.lineEdit.text()
        self.password = self.lineEdit_2.text()
        self.date = self.dateEdit.date().toPyDate()
        self.gender = self.comboBox.currentText()
        self.pushButton_6.hide()
        self.pushButton_2.pressed.connect(self.forg_password_button)
        self.pushButton_5.pressed.connect(self.log_in)
        self.pushButton_3.pressed.connect(self.register_button)
        self.pushButton_6.pressed.connect(self.back_log_in)



    def register(self):
        print('регистре')
        self.lineEdit.setStyleSheet("QLineEdit"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.lineEdit_2.setStyleSheet("QLineEdit"
                                      "{"
                                      "border : 0px solid black;"
                                      "border-color : red"
                                      "}"
                                      )
        self.dateEdit.setStyleSheet("QDateEdit"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.comboBox.setStyleSheet("QComboBox"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.name = self.lineEdit.text()
        self.password = self.lineEdit_2.text()
        self.date = self.dateEdit.date().toPyDate()
        self.gender = self.comboBox.currentText()
        count_of_warning = 0
        if len(self.name.strip()) == 0: #check the name to accuracy
            self.lineEdit.setStyleSheet("QLineEdit"
                                        "{"
                                        "border : 3px solid black;"
                                        "border-color : red"
                                        "}"
                                          )
            count_of_warning += 1


        if  len(self.password.strip()) == 0 or not (8 <= len(self.password.strip()) <= 24): #check the password to accuracy
            self.lineEdit_2.setStyleSheet("QLineEdit"
                                        "{"
                                        "border : 3px solid black;"
                                        "border-color : red"
                                        "}"
                                          )
            count_of_warning += 1


        if datetime.now().date().year - self.date.year <= 13: # check the age to accuracy
            self.dateEdit.setStyleSheet("QDateEdit"
                                          "{"
                                          "border : 3px solid black;"
                                          "border-color : red"
                                          "}"
                                          )
            count_of_warning += 1


        if self.gender not in ['Male', 'Female']:
            self.comboBox.setStyleSheet("QComboBox"
                                        "{"
                                        "border : 3px solid black;"
                                        "border-color : red"
                                        "}"
                                        )
            count_of_warning += 1


        if count_of_warning == 0:
            message_sender = requests.get('https://theyablo4ko.pythonanywhere.com/registrar',
                                            params={'name':self.name,
                                                    'password':self.password,
                                                    'birthday':self.date,
                                                    'gender':self.gender[:1]}).json()

            if message_sender == 1:
                self.label_5.setText('registration was successful')
                self.label_5.show()


            else:
                self.label_5.setText('name is already taken')
                self.label_5.show()

    def register_button(self):
        self.pushButton_5.disconnect()
        self.pushButton_5.pressed.connect(self.register)
        self.label_4.setText('Register Form')
        self.label_4.show()
        self.pushButton_5.setText('Register')
        self.label_2.show()
        self.comboBox.show()
        self.dateEdit.show()
        self.pushButton_6.show()
        self.lineEdit_2.show()
        self.label_5.hide()


    def log_in(self):
        self.lineEdit.setStyleSheet("QLineEdit"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.lineEdit_2.setStyleSheet("QLineEdit"
                                      "{"
                                      "border : 0px solid black;"
                                      "border-color : red"
                                      "}"
                                      )
        self.name = self.lineEdit.text()
        self.password = self.lineEdit_2.text()
        self.pushButton_5.setText('Log In')
        count_of_warning = 0
        if not (len(self.name.strip()) == 0 or len(self.password.strip()) == 0 or 8 >= len(self.password) >= 25):
            log_in_checker = requests.get('https://theyablo4ko.pythonanywhere.com/log_in',
                                          params={'name': self.name,
                                              'password': self.password
                                                  }).json()



            if log_in_checker == 1:
                self.hide()
                m.show()
                m.label_3.setText(f'{self.name}')
                m.timer.start(1000)


            else:
                self.label_5.setText('name or password is incorrect')
                self.label_5.show()




        else:
            if len(self.name.strip()) == 0:  # check the name to accuracy
                self.lineEdit.setStyleSheet("QLineEdit"
                                                "{"
                                                "border : 3px solid black;"
                                                "border-color : red"
                                                "}"
                                                )
                count_of_warning += 1


            if len(self.password.strip()) == 0 or 8 >= len(self.password) >= 25:  # check the password to accuracy
                self.lineEdit_2.setStyleSheet("QLineEdit"
                                                  "{"
                                                  "border : 3px solid black;"
                                                  "border-color : red"
                                                  "}"
                                                  )
                count_of_warning += 1

            if count_of_warning == 0:
                self.label_5.setText('all data correct')
                self.label_5.show()

            else:
                self.label_5.setText('name or password is incorrect')
                self.label_5.show()


    def back_log_in(self):
        self.pushButton_5.disconnect()
        self.pushButton_5.pressed.connect(self.log_in)
        self.label_4.setText('Log In Form')
        self.pushButton_5.setText('Log In')
        self.comboBox.hide()
        self.dateEdit.hide()
        self.label_2.hide()
        self.pushButton_6.hide()
        self.lineEdit_2.show()
        self.label_5.hide()

    def forg_password_button(self):
        self.pushButton_5.disconnect()
        self.pushButton_6.show()
        self.lineEdit_2.hide()
        self.label_2.show()
        self.dateEdit.show()
        self.comboBox.show()
        self.pushButton_5.setText('Confirm')
        self.pushButton_5.pressed.connect(self.forg_password)
        self.label_4.setText('Pswrd resovery Form')
        self.label_5.hide()


    def forg_password(self):
        self.lineEdit.setStyleSheet("QLineEdit"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.dateEdit.setStyleSheet("QDateEdit"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        self.comboBox.setStyleSheet("QComboBox"
                                    "{"
                                    "border : 0px solid black;"
                                    "border-color : red"
                                    "}"
                                    )
        print('восстанвление')

        self.name = self.lineEdit.text()
        self.date = self.dateEdit.date().toPyDate()
        self.gender = self.comboBox.currentText()
        count_of_warning = 0
        if len(self.name.strip()) != 0 and self.gender in ['Male', 'Female']:
            check_data = requests.get('https://theyablo4ko.pythonanywhere.com/forg_pswd',
                                          params={'name':self.name,
                                              'gender':self.gender[:1],
                                              'birthday':self.date
                                                  }).json()
            if check_data != 0:
                self.label_5.show()
                self.label_5.setText('Your password ' + check_data['uPassword'])
        else:
            if len(self.name.strip()) == 0:  # check the name to accuracy
                self.lineEdit.setStyleSheet("QLineEdit"
                                            "{"
                                            "border : 3px solid black;"
                                            "border-color : red"
                                            "}"
                                            )
                count_of_warning += 1

            if len(self.password.strip()) == 0 or 8 >= len(self.password) >= 25:  # check the password to accuracy
                self.lineEdit_2.setStyleSheet("QLineEdit"
                                              "{"
                                              "border : 3px solid black;"
                                              "border-color : red"
                                              "}"
                                              )
                count_of_warning += 1
            if datetime.now().date().year - self.date.year <= 13:  # check the age to accuracy
                self.dateEdit.setStyleSheet("QDateEdit"
                                            "{"
                                            "border : 3px solid black;"
                                            "border-color : red"
                                            "}"
                                            )
                count_of_warning += 1

            if self.gender not in ['Male', 'Female']:
                self.comboBox.setStyleSheet("QComboBox"
                                            "{"
                                            "border : 3px solid black;"
                                            "border-color : red"
                                            "}"
                                            )
                count_of_warning += 1
            if count_of_warning > 0:
                self.label_5.show()
                self.label_5.setText('password recovery is not possible')



app = QtWidgets.QApplication([])
window = ExampleApp()
# m = messanger.ExampleApp()
window.show()
app.exec_()