
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                               QFontComboBox, QSpinBox, QPushButton, QFormLayout)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, Signal

from config import Config


class SettingsDialog(QDialog):
    font_changed = Signal(str, int, int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.config = Config()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('设置')
        self.setModal(True)

        layout = QVBoxLayout()

        form_layout = QFormLayout()

        self.font_combo = QFontComboBox()
        self.font_combo.setCurrentFont(QFont(self.config.get('font_family')))
        form_layout.addRow('字体:', self.font_combo)

        self.time_font_spin = QSpinBox()
        self.time_font_spin.setRange(8, 72)
        self.time_font_spin.setValue(self.config.get('time_font_size'))
        form_layout.addRow('时间字号:', self.time_font_spin)

        self.date_font_spin = QSpinBox()
        self.date_font_spin.setRange(8, 48)
        self.date_font_spin.setValue(self.config.get('date_font_size'))
        form_layout.addRow('日期字号:', self.date_font_spin)

        self.port_spin = QSpinBox()
        self.port_spin.setRange(1024, 65535)
        self.port_spin.setValue(self.config.get('port'))
        form_layout.addRow('单实例端口:', self.port_spin)

        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        ok_btn = QPushButton('确定')
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton('取消')
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addStretch()
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def get_settings(self):
        return (
            self.font_combo.currentFont().family(),
            self.time_font_spin.value(),
            self.date_font_spin.value(),
            self.port_spin.value()
        )

