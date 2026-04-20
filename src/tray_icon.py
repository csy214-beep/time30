
import os
import sys
import subprocess
from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QApplication, QStyle
from PySide6.QtGui import QIcon, QAction, QPainter, QColor, QFont, QPixmap, QActionGroup
from PySide6.QtCore import Qt

from config import Config
from settings_dialog import SettingsDialog


class TrayIcon(QSystemTrayIcon):
    def __init__(self, time_display, parent=None):
        super().__init__(parent)
        self.time_display = time_display
        self.config = Config()
        self.initUI()
        self.initMenu()

    def initUI(self):
        icon = self.create_tray_icon()
        self.setIcon(icon)
        self.setToolTip('Time30')

    def create_tray_icon(self):
        pixmap = QPixmap(64, 64)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)

        painter.setBrush(QColor(60, 60, 60, 200))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(4, 4, 56, 56, 10, 10)

        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont('Arial', 24, QFont.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignCenter, 'T30')
        painter.end()

        return QIcon(pixmap)

    def initMenu(self):
        menu = QMenu()

        self.toggle_action = QAction('显示', self)
        self.toggle_action.triggered.connect(self.time_display.toggle_visibility)
        menu.addAction(self.toggle_action)
        self.update_toggle_text()

        menu.addSeparator()

        # 这是个好东西啊
        time_format_group = QActionGroup(self)
        self.format_12 = QAction('12小时制', self)
        self.format_12.setCheckable(True)
        self.format_24 = QAction('24小时制', self)
        self.format_24.setCheckable(True)
        self.format_30 = QAction('30小时制', self)
        self.format_30.setCheckable(True)
        self.format_30.setToolTip('0-6点显示为前一天的24-30点')

        time_format_group.addAction(self.format_12)
        time_format_group.addAction(self.format_24)
        time_format_group.addAction(self.format_30)

        self.format_12.triggered.connect(lambda: self.set_time_format('12'))
        self.format_24.triggered.connect(lambda: self.set_time_format('24'))
        self.format_30.triggered.connect(lambda: self.set_time_format('30'))

        self.update_format_actions()

        menu.addAction(self.format_12)
        menu.addAction(self.format_24)
        menu.addAction(self.format_30)

        menu.addSeparator()

        self.on_top_action = QAction('窗口置顶', self)
        self.on_top_action.setCheckable(True)
        self.on_top_action.triggered.connect(self.toggle_on_top)
        self.update_on_top_action()
        menu.addAction(self.on_top_action)

        menu.addSeparator()

        font_action = QAction('字体设置', self)
        font_action.triggered.connect(self.show_font_settings)
        menu.addAction(font_action)

        open_folder_action = QAction('打开程序目录', self)
        open_folder_action.triggered.connect(self.open_program_folder)
        menu.addAction(open_folder_action)

        menu.addSeparator()

        quit_action = QAction('退出', self)
        quit_action.triggered.connect(QApplication.quit)
        menu.addAction(quit_action)

        self.setContextMenu(menu)

        self.time_display.visibility_changed.connect(self.update_toggle_text)

    def update_toggle_text(self, visible=None):
        if visible is None:
            visible = self.time_display.isVisible()
        self.toggle_action.setText('隐藏' if visible else '显示')

    def set_time_format(self, fmt):
        self.time_display.set_time_format(fmt)
        self.update_format_actions()

    def update_format_actions(self):
        fmt = self.config.get('time_format')
        self.format_12.setChecked(fmt == '12')
        self.format_24.setChecked(fmt == '24')
        self.format_30.setChecked(fmt == '30')

    def update_on_top_action(self):
        self.on_top_action.setChecked(self.config.get('window_on_top'))

    def toggle_on_top(self):
        self.time_display.toggle_on_top()
        self.update_on_top_action()

    def show_font_settings(self):
        dialog = SettingsDialog(self.parent())
        if dialog.exec():
            family, time_size, date_size, port = dialog.get_settings()
            self.time_display.set_font(family)
            self.time_display.set_font_sizes(time_size, date_size)
            self.config.set('port', port)

    def open_program_folder(self):
        if getattr(sys, 'frozen', False):
            program_dir = os.path.dirname(sys.executable)
        else:
            program_dir = os.path.dirname(os.path.abspath(__file__))

        if sys.platform == 'win32':
            os.startfile(program_dir)
        elif sys.platform == 'darwin':
            subprocess.Popen(['open', program_dir])
        else:
            subprocess.Popen(['xdg-open', program_dir])

