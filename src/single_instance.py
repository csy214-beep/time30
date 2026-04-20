
import socket
import sys
from PySide6.QtWidgets import QMessageBox


class SingleInstance:
    def __init__(self, port):
        self.port = port
        self._socket = None
        self._lock_acquired = False

    def check(self):
        try:
            self._socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self._socket.bind(('127.0.0.1', self.port))
            self._lock_acquired = True
            return True
        except socket.error:
            self._lock_acquired = False
            return False

    def release(self):
        if self._socket:
            try:
                self._socket.close()
            except:
                pass
            self._socket = None
            self._lock_acquired = False


def check_single_instance(port):
    singleton = SingleInstance(port)
    if singleton.check():
        return singleton
    else:
        return None


def show_duplicate_message():
    app = None
    try:
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Warning)
        msg_box.setWindowTitle('Time30')
        msg_box.setText('程序已经在运行中！')
        msg_box.setInformativeText('另一个 Time30 实例正在运行。')
        msg_box.setStandardButtons(QMessageBox.Ok)
        msg_box.exec()
    except Exception as e:
        print(f'程序已经在运行中！Error: {e}')
    finally:
        sys.exit(1)

