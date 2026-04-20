# Time30

一个优雅的时间显示工具，支持多种时制切换。

## 功能特性

- 🕐 三种时制：12小时制、24小时制、30小时制
- 🎨 可自定义字体和字号
- 🖼️ 透明背景的悬浮窗口
- 📌 窗口置顶/置底切换
- 🔧 系统托盘控制
- 🔒 单实例运行
- 📅 日期和星期显示

## 30小时制说明

30小时制是一种特殊的时间表示方式：

- 0-6点显示为前一天的24-30点
- 日期相应也会显示为前一天
- 这种方式适合熬夜党，让深夜感觉不那么晚

## 安装和运行

### 依赖

```bash
pip install PySide6
```

### 运行

```bash
cd src
python main.py
```

## 配置

配置文件会自动保存为 `time30_config.json`，包含以下设置：

- `time_format`: 时制格式 (12/24/30)
- `font_family`: 字体名称
- `time_font_size`: 时间字号
- `date_font_size`: 日期字号
- `window_on_top`: 窗口是否置顶
- `window_visible`: 窗口是否可见
- `y_offset`: 窗口垂直位置
- `port`: 单实例运行使用的端口

## 作者

Pfolg

## 许可证

MIT License
