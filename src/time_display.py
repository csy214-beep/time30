
import sys
from datetime import datetime, timedelta
from PySide6.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QFont

from config import Config


class TimeDisplay(QWidget):
    visibility_changed = Signal(bool)

    def __init__(self):
        super().__init__()
        self.config = Config()
        self.initUI()
        self.initTimer()

    def initUI(self):
        self.setWindowTitle('Time30')
        self.update_window_flags()
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setFocusPolicy(Qt.NoFocus)
        self.setStyleSheet('background-color: rgba(0, 0, 0, 0.3); border-radius: 8px;')

        layout = QVBoxLayout()
        layout.setContentsMargins(16, 8, 16, 8)

        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignCenter)

        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignCenter)

        self.update_fonts()

        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)

        self.setLayout(layout)
        self.updateTime()

        if not self.config.get('window_visible'):
            self.hide()

    def update_window_flags(self):
        if self.config.get('window_on_top'):
            self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint | Qt.Tool)
        else:
            self.setWindowFlags(Qt.WindowStaysOnBottomHint | Qt.FramelessWindowHint | Qt.Tool)

    def update_fonts(self):
        font_family = self.config.get('font_family')
        time_size = self.config.get('time_font_size')
        date_size = self.config.get('date_font_size')

        self.time_label.setFont(QFont(font_family, time_size, QFont.Bold))
        self.time_label.setStyleSheet('color: white;')
        self.date_label.setFont(QFont(font_family, date_size))
        self.date_label.setStyleSheet('color: white;')

    def showEvent(self, event):
        super().showEvent(event)
        self.adjustSize()
        self.moveToTop()

    def moveToTop(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        window_geometry = self.frameGeometry()
        x = (screen_geometry.width() - window_geometry.width()) // 2
        y = self.config.get('y_offset')
        self.move(x, y)

    def initTimer(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.updateTime)
        self.timer.start(20)

    def updateTime(self):
        now = datetime.now()
        time_format = self.config.get('time_format')

        if time_format == '30':
            hour = now.hour + 24 if now.hour < 6 else now.hour
            time_str = f"{hour:02d}:{now.minute:02d}:{now.second:02d}"
            display_date = now - timedelta(days=1) if now.hour < 6 else now
        elif time_format == '12':
            hour = now.hour % 12
            if hour == 0:
                hour = 12
            ampm = 'AM' if now.hour < 12 else 'PM'
            time_str = f"{hour:02d}:{now.minute:02d}:{now.second:02d} {ampm}"
            display_date = now
        else:
            time_str = f"{now.hour:02d}:{now.minute:02d}:{now.second:02d}"
            display_date = now

        date_str = display_date.strftime("%Y-%m-%d")
        weekday_str = display_date.strftime("%a")
        date_with_weekday = f"{date_str} {weekday_str}"

        self.time_label.setText(time_str)
        self.date_label.setText(date_with_weekday)

    def toggle_visibility(self):
        if self.isVisible():
            self.hide()
            self.config.set('window_visible', False)
            self.visibility_changed.emit(False)
        else:
            self.show()
            self.config.set('window_visible', True)
            self.visibility_changed.emit(True)

    def set_time_format(self, fmt):
        self.config.set('time_format', fmt)
        self.updateTime()
        self.adjustSize()
        self.moveToTop()

    def toggle_on_top(self):
        current = self.config.get('window_on_top')
        self.config.set('window_on_top', not current)
        self.hide()
        self.update_window_flags()
        self.show()

    def set_font(self, family):
        self.config.set('font_family', family)
        self.update_fonts()

    def set_font_sizes(self, time_size, date_size):
        self.config.set('time_font_size', time_size)
        self.config.set('date_font_size', date_size)
        self.update_fonts()
        self.adjustSize()
        self.moveToTop()

