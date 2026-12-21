from PySide6.QtWidgets import *

class HomeScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
            QWidget {
                background-color: #0b0b0c;
                font-size: 14px;
            }
        """)

        layout = QHBoxLayout(self)
        layout.addSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        self.setFixedSize(1200, 700)
        self.setWindowTitle("DarkHook")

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

        for button in (self.home_button, self.live_logs_button, self.attackers_button, self.settings_button):
            self.sidebar_buttons.addButton(button)
            sidebar_layout.addWidget(button)

        self.sidebar_buttons.buttonClicked.connect(self.change_page)
        self.home_button.setChecked(True)

        sidebar_layout.addStretch()

        layout.addWidget(sidebar)
        layout.addStretch()

    def change_page(self, button):
        print(button.text())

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