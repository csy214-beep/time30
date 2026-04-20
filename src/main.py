
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from config import Config
from single_instance import check_single_instance, show_duplicate_message
from time_display import TimeDisplay
from tray_icon import TrayIcon


def main():
    config = Config()
    port = config.get('port')

    singleton = check_single_instance(port)
    if singleton is None:
        show_duplicate_message()
        return

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    time_display = TimeDisplay()
    tray = TrayIcon(time_display)
    tray.show()

    time_display.show()

    exit_code = app.exec()
    singleton.release()
    sys.exit(exit_code)


if __name__ == '__main__':
    main()

