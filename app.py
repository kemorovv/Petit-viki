from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QUrl, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QLabel, QMainWindow, QPushButton, QSizePolicy, QStackedWidget, QVBoxLayout, QWidget
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView

ROOT = Path(__file__).resolve().parent
SITES = [
    ("Магазин Гленна", "Ежедневный рынок", "https://gameta.gg/petit-planet/ru/glenns-goods/"),
    ("Petit Planet Wiki", "Гайды и инструменты", "https://petitplanet.life/ru/"),
]

STYLE = """
QMainWindow, QWidget#root { background: #171534; color: #30284a; }
QWidget#shell { background: #f8efdc; border: 1px solid #d8c5a1; border-radius: 20px; }
QFrame#topbar { background: #272254; border-radius: 18px; }
QLabel#brand { color: #fff8e9; font-size: 21px; font-weight: 800; }
QLabel#subtitle { color: #cfc9ee; font-size: 11px; }
QPushButton { border: 0; border-radius: 10px; padding: 9px 14px; font-size: 12px; font-weight: 700; }
QPushButton#siteButton { background: #eee2c7; color: #483b68; }
QPushButton#siteButton:hover { background: #fff5dc; }
QPushButton#siteButton[selected="true"] { background: #c5b8ff; color: #272254; }
QPushButton#toolButton { background: #3c3570; color: #f8efdc; padding: 8px 11px; }
QPushButton#toolButton:hover { background: #544b8c; }
QLabel#status { color: #6e618d; padding: 3px 10px; font-size: 11px; }
QWebEngineView { background: #fffaf0; border: 1px solid #d8c5a1; border-radius: 12px; }
"""


class SiteView(QWebEngineView):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.settings().setAttribute(QWebEngineSettings.WebAttribute.FullScreenSupportEnabled, True)
        self.settings().setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        self.settings().setAttribute(QWebEngineSettings.WebAttribute.LocalStorageEnabled, True)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Petit-viki")
        self.setMinimumSize(980, 680)
        self.resize(1280, 820)
        self.setStyleSheet(STYLE)
        self.views: list[SiteView] = []
        self.site_buttons: list[QPushButton] = []
        self.stack = QStackedWidget()
        self.status = QLabel("Готово к путешествию по Petit Planet")
        self.status.setObjectName("status")
        self._build_ui()
        self._load_sites()

    def _build_ui(self) -> None:
        root = QWidget(objectName="root")
        outer = QVBoxLayout(root)
        outer.setContentsMargins(18, 18, 18, 18)
        shell = QWidget(objectName="shell")
        layout = QVBoxLayout(shell)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        topbar = QFrame(objectName="topbar")
        top = QHBoxLayout(topbar)
        top.setContentsMargins(16, 12, 16, 12)
        brand_box = QVBoxLayout()
        brand = QLabel("✦ Petit-viki", objectName="brand")
        subtitle = QLabel("уютный навигатор по Petit Planet", objectName="subtitle")
        brand_box.addWidget(brand)
        brand_box.addWidget(subtitle)
        top.addLayout(brand_box)
        top.addStretch()
        for index, (title, description, _) in enumerate(SITES):
            button = QPushButton(f"{title}\n{description}", objectName="siteButton")
            button.setProperty("selected", False)
            button.setCheckable(True)
            button.setMinimumWidth(170)
            button.clicked.connect(lambda checked=False, i=index: self.switch_site(i))
            self.site_buttons.append(button)
            top.addWidget(button)
        top.addSpacing(8)
        for text, slot in (("‹", self.go_back), ("›", self.go_forward), ("↻", self.reload)):
            button = QPushButton(text, objectName="toolButton")
            button.setFixedWidth(38)
            button.clicked.connect(slot)
            top.addWidget(button)
        layout.addWidget(topbar)
        layout.addWidget(self.stack, 1)
        layout.addWidget(self.status)
        outer.addWidget(shell, 1)
        self.setCentralWidget(root)

    def _load_sites(self) -> None:
        for _, _, url in SITES:
            view = SiteView()
            view.urlChanged.connect(self._url_changed)
            view.loadStarted.connect(lambda: self.status.setText("Загрузка страницы…"))
            view.loadFinished.connect(lambda ok: self.status.setText("Страница загружена" if ok else "Не удалось загрузить страницу"))
            self.views.append(view)
            self.stack.addWidget(view)
        self.switch_site(0)
        for index, (_, _, url) in enumerate(SITES):
            self.views[index].setUrl(QUrl(url))

    def switch_site(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.site_buttons):
            button.setChecked(i == index)
            button.setProperty("selected", i == index)
            button.style().unpolish(button)
            button.style().polish(button)
        self.status.setText(SITES[index][0])

    def _url_changed(self, url: QUrl) -> None:
        sender = self.sender()
        if sender in self.views:
            self.status.setText(url.toString())

    def go_back(self) -> None:
        self.stack.currentWidget().back()

    def go_forward(self) -> None:
        self.stack.currentWidget().forward()

    def reload(self) -> None:
        self.stack.currentWidget().reload()


def main() -> int:
    QApplication.setApplicationName("Petit-viki")
    QApplication.setOrganizationName("kemorovv")
    app = QApplication(sys.argv)
    icon = ROOT / "assets" / "icon.png"
    if icon.exists():
        app.setWindowIcon(QIcon(str(icon)))
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
