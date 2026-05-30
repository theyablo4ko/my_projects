import sys

from PIL import ImageGrab as ig
import requests
import os
import time
import PIL
import subprocess


from PyQt5 import QtCore, QtGui, QtWidgets
import tools_ui
from urllib3 import request


class tools(QtWidgets.QMainWindow, tools_ui.Ui_tools):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.screenshot.pressed.connect(self.screenshot_func)
        self.stop_all.pressed.connect(self.stop_all_func)
        self.push_code.pressed.connect(self.code_to_exec_func)


    def stop_all_func(self):
        stop_request = requests.get('https://theyablo4ko.pythonanywhere.com/tools',
                                         params={'id':"99"})


    def screenshot_func(self):
        tool_id = '1'
        screenshot_request = requests.get('https://theyablo4ko.pythonanywhere.com/tools',
                                         params={'id':tool_id}
                                         )
        time.sleep(6)
        check_result = requests.get('https://theyablo4ko.pythonanywhere.com/tools/screenshot')
        if str(check_result.text) == '1':
            self.state.setText('Succesful')
        else:
            self.state.setText('No Succesful')

        response = requests.get('https://theyablo4ko.pythonanywhere.com/screenshot_download/')
        if response.status_code == 200:
            with open('1.png', 'wb') as f:
                f.write(response.content)

        subprocess.Popen(('start', '1.png'), shell = True)


    def code_to_exec_func(self):
        tool_id = '2'
        choosed = self.code_choose.currentText()
        if choosed == '':
            app = QtWidgets.QApplication(sys.argv)
            qf = QtWidgets.QFileDialog()
            file = qf.getOpenFileName(parent=None, caption="Выбрать файл", directory="C:/Users/Pasha/Downloads",
                                      filter='Все файлы (*);;Код для отправки(*.txt)')[0]
        # print(file, type(file))
        file_open = open(file, 'rb')

        exec_request = requests.get('https://theyablo4ko.pythonanywhere.com/tools',
                                    params={
                                        'id':tool_id
                                    })
        file_send = requests.post('https://theyablo4ko.pythonanywhere.com/tools/code_to_exec',
                                    files={
                                        'code':file_open
                                    })
        print(file_send.text, file_send)
        print('выполнилось')




app = QtWidgets.QApplication([])
tools_window = tools()
tools_window.show()
app.exec_()