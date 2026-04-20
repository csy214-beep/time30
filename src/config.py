
import json
import os

CONFIG_FILE = 'time30_config.json'

DEFAULT_CONFIG = {
    'time_format': '30',
    'font_family': 'Maple Mono NF CN',
    'time_font_size': 24,
    'date_font_size': 12,
    'window_on_top': False,
    'window_visible': True,
    'y_offset': 20,
    'port': 54321
}


class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load()
        return cls._instance

    def _load(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    self._config = {**DEFAULT_CONFIG, **json.load(f)}
            except:
                self._config = DEFAULT_CONFIG.copy()
        else:
            self._config = DEFAULT_CONFIG.copy()

    def save(self):
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self._config, f, ensure_ascii=False, indent=2)

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value
        self.save()

