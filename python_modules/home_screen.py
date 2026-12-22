from PySide6.QtWidgets import *
from PySide6.QtGui import QFontDatabase, QFont


class DefaultScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName("defaultscreen")
        self.setStyleSheet("""
            #defaultscreen {
                background-color: #0b0b0c;
                font-size: 14px;
            }
        """)

        layout = QHBoxLayout(self)
        layout.addSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        self.setFixedSize(1200, 700)
        self.setWindowTitle("DarkHook")

        self.pages = QStackedWidget()
        self.pages.addWidget(HomeScreen())
        self.pages.addWidget(LiveLogsScreen())
        self.pages.addWidget(AttackersScreen())
        self.pages.addWidget(SettingsScreen())

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            #sidebar {
                border-right: 1px solid #26262a;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setSpacing(5)

        self.home_button = SideBarButton("Home")
        self.live_logs_button = SideBarButton("Live Logs")
        self.attackers_button = SideBarButton("Attackers")
        self.settings_button = SideBarButton("Settings")

        self.sidebar_buttons = QButtonGroup(self)
        self.sidebar_buttons.setExclusive(True)

        buttons = (self.home_button, self.live_logs_button, self.attackers_button, self.settings_button)

        for index, button in enumerate(buttons):
            self.sidebar_buttons.addButton(button, index)
            sidebar_layout.addWidget(button)

        self.sidebar_buttons.idClicked.connect(self.pages.setCurrentIndex)
        self.home_button.setChecked(True)

        sidebar_layout.addStretch()

        layout.addWidget(sidebar)
        layout.addWidget(self.pages, 1)

class HomeScreen(QWidget):
    def __init__(self):
        super().__init__()

        grid = QGridLayout(self)
        grid.setContentsMargins(10, 10, 10, 10)
        grid.setSpacing(15)

        label = QLabel("Home")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)
        self.status_dot = QLabel("Status dot")
        self.status_label = QLabel("Stopped")
        self.status_label.setStyleSheet("color: #9a9aa0;")

        status_layout = QHBoxLayout()

        status_layout.addStretch()
        status_layout.addWidget(self.status_dot)
        status_layout.addWidget(self.status_label)

        self.attacks_today_card = self.create_card("Attacks today", "0")
        self.unique_ips_card = self.create_card("Unique IPs", "0")
        self.active_services_card = self.create_card("Active services", "0")

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("TIME", "IP", "Service", "Attempt"))
        self.table.setShowGrid(False)

        grid.addWidget(label, 0, 0, 1, 2)
        grid.addLayout(status_layout, 0, 0, 1, 3)
        grid.addWidget(self.attacks_today_card, 1, 0)
        grid.addWidget(self.unique_ips_card, 1, 1)
        grid.addWidget(self.active_services_card, 1, 2)
        grid.addWidget(self.table, 2, 0, 1, 3)
        grid.setRowStretch(4, 1)

    def create_card(self, title, value):
        frame = QFrame()
        frame.setObjectName("cardframe")
        frame.setStyleSheet("""
            #cardframe {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 12px;
            }
        """)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 16, 20, 16)

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)

        value_label = QLabel(value)
        value_label.setStyleSheet("font-size: 32px; font-weight: 600;")

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        return frame

class LiveLogsScreen(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.setContentsMargins(10, 10, 10, 10)

        label = QLabel("Live Logs")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        layout.addWidget(label)
        layout.addStretch()

class AttackersScreen(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.setContentsMargins(10, 10, 10, 10)

        label = QLabel("Attackers")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        layout.addWidget(label)
        layout.addStretch()

class SettingsScreen(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.setContentsMargins(10, 10, 10, 10)

        label = QLabel("Settings")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        layout.addWidget(label)
        layout.addStretch()

class SideBarButton(QPushButton):
    def __init__(self, name):
        super().__init__()

        self.setText(name)
        self.setCheckable(True)

        self.setStyleSheet("""
            QPushButton {
                text-align: left;
                padding: 12px 14px;
                border: 1px solid transparent;
                border-radius: 8px;
                color: #b4b4b8;
            }
            
            QPushButton:hover {
                background-color: #1c1c1f;
                color: white;
            }
            
            QPushButton:checked {
                background-color: #26262a;
                color: white;
            }
        """)