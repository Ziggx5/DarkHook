from PySide6.QtWidgets import *
from PySide6.QtGui import Qt, QPixmap
from python_modules.database_manipulation import connect_db, add_event
from python_modules.fake_http import run_server
from python_modules.find_path import get_asset_path

class DefaultPage(QWidget):
    def __init__(self):
        super().__init__()

        #run_server()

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
        self.pages.addWidget(HomePage())
        self.pages.addWidget(LiveLogsPage())
        self.pages.addWidget(AttackersPage())
        self.pages.addWidget(ServicesPage())
        self.pages.addWidget(SettingsPage())

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            #sidebar {
                border: none;
                border-right: 1px solid #26262a;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setSpacing(5)

        self.home_button = SideBarButton("Home")
        self.live_logs_button = SideBarButton("Live Logs")
        self.attackers_button = SideBarButton("Attackers")
        self.services_button = SideBarButton("Services")
        self.settings_button = SideBarButton("Settings")

        self.sidebar_buttons = QButtonGroup(self)
        self.sidebar_buttons.setExclusive(True)

        buttons = (self.home_button, self.live_logs_button, self.attackers_button,self.services_button, self.settings_button)

        for index, button in enumerate(buttons):
            self.sidebar_buttons.addButton(button, index)
            sidebar_layout.addWidget(button)

        self.sidebar_buttons.idClicked.connect(self.pages.setCurrentIndex)
        self.home_button.setChecked(True)

        sidebar_layout.addStretch()

        layout.addWidget(sidebar)
        layout.addWidget(self.pages, 1)

class HomePage(QWidget):
    def __init__(self):
        super().__init__()
        self.setContentsMargins(10, 10, 10, 10)

        grid = QGridLayout(self)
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
        self.table = EventTable()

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

class EventTable(QFrame):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)

        self.setObjectName("eventtable")

        self.setStyleSheet("""
            #eventtable {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 12px;                
            }
        """)

        label = QLabel("Latest events")
        label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: 600;
            }
        """)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Time", "IP", "Service", "Attempt"))
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QTableWidget.SelectionMode.NoSelection)
        self.table.setRowCount(8)
        self.table.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.table.verticalHeader().hide()
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: transparent;
                border: none;
                outline: none;
            }
            
            QTableWidget::item {
                padding: 0px 8px;
                border-bottom: 1px solid #26262a;
            }
            
            QScrollBar:vertical {
                background-color: transparent;
                width: 10px;
                margin: 0px;
            }
            
            QScrollBar::handle:vertical {
                background: #3a3a40;
                border-radius: 5px;
                min-height: 30px;
            }
            
            QScrollBar::handle:vertical:hover {
                background: #55555c;
            }
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        header = self.table.horizontalHeader()
        header.setStyleSheet("""
            QHeaderView {
                background-color: #141416;
            }
            
            QHeaderView::section {
                background-color: transparent;
                color: #9a9aa0;
                border: none;
                border-bottom: 1px solid #26262a;
                border-top: 1px solid #26262a;
                padding: 8px;
                font-weight: 600;
            }          
        """)
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.table.setItem(0, 0, QTableWidgetItem("13:23:02"))
        self.table.setItem(0, 1, QTableWidgetItem("203.0.133.23"))
        self.table.setItem(0, 2, QTableWidgetItem("http"))
        self.table.setItem(0, 3, QTableWidgetItem("GET /.env"))

        layout.addWidget(label)
        layout.addWidget(self.table)

class LiveLogsPage(QWidget):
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

class AttackersPage(QWidget):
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

class SettingsPage(QWidget):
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

class ServicesPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QGridLayout(self)
        layout.setSpacing(15)
        self.setContentsMargins(10, 10, 10, 10)

        label = QLabel("Services")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        self.http_card = ServiceCard("HTTP", "8080", "testbanner")
        self.ssh_card = ServiceCard("SSH", "2222", "testbanner")
        self.ftp_card = ServiceCard("FTP", "2121", "testbanner")
        self.telnet_card = ServiceCard("Telnet", "2323", "testbanner")

        layout.addWidget(label, 0, 0, 1, 4)
        layout.addWidget(self.http_card, 1, 0)
        layout.addWidget(self.ssh_card, 1, 1)
        layout.addWidget(self.ftp_card, 1, 2)
        layout.addWidget(self.telnet_card, 2, 0)
        layout.setRowStretch(4, 1)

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
                font: 14px;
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

class ServiceCard(QFrame):
    def __init__(self, title, port, banner):
        super().__init__()

        self.setObjectName("service_card")
        self.setStyleSheet("""
            #service_card {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 12px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(10)

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 600;
            }
        """)

        status_dot = QLabel()
        status_dot.setPixmap(QPixmap(f"{get_asset_path()}/status_dot_stopped.png").scaled(11, 11, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))

        status_label = QLabel("Status")
        status_label.setStyleSheet("color: #9a9aa0;")

        header_layout = QHBoxLayout()
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(status_dot, alignment=Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(status_label, alignment=Qt.AlignmentFlag.AlignCenter)

        self.port_input = self.create_input("Port", port)
        self.banner_input = self.create_input("Banner", banner)

        self.connections_today = QLabel("Connections today")
        self.connections_today.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)
        self.last_connection_time = QLabel("Last:")
        self.last_connection_time.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)

        stats_layout = QHBoxLayout()

        stats_layout.addWidget(self.connections_today)
        stats_layout.addStretch()
        stats_layout.addWidget(self.last_connection_time)

        self.start_button = QPushButton("Start")
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #26262a;
                color: white;
                border: 1px solid transparent;
                border-radius: 8px;
                padding: 10px 14px;
            }
            
            QPushButton:hover {
                background-color: #303034;
            }
            
            QPushButton:focus {
                border-color: #b4b4b8;
            }
        """)

        layout.addLayout(header_layout)
        layout.addLayout(self.port_input)
        layout.addLayout(self.banner_input)
        layout.addLayout(stats_layout)
        layout.addWidget(self.start_button)

    def create_input(self, title, value):
        layout = QVBoxLayout()

        label = QLabel(title)
        label.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)

        input_line = QLineEdit(value)
        input_line.setStyleSheet("""
            QLineEdit {
                background-color: #0b0b0c;
                border: 1px solid #26262a;
                border-radius: 8px;
                padding: 8px 10px;
                color: #e8e8ea;
            }
            
            QLineEdit:focus {
                border-color: #b4b4b8;
            }
        """)

        layout.addWidget(label)
        layout.addWidget(input_line)

        return layout