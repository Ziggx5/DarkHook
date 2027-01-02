import os.path
from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *
from python_modules.fake_http import FakeHttp
from python_modules.find_path import get_asset_path
from python_modules.database_manipulation import load_event
from python_modules.darkhook import get_database_path, get_database_size
from python_modules.notifier import Notifier

class DefaultPage(QWidget):
    def __init__(self):
        super().__init__()

        self.notifier = Notifier()
        self.notifier.new_event_signal.connect(self.update_tables)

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

        self.home_page = HomePage()
        self.logs_page = LogsPage()
        self.attackers_page = AttackersPage()
        self.services_page = ServicesPage(self.notifier)
        self.settings_page = SettingsPage()

        self.pages.addWidget(self.home_page)
        self.pages.addWidget(self.logs_page)
        self.pages.addWidget(self.attackers_page)
        self.pages.addWidget(self.services_page)
        self.pages.addWidget(self.settings_page)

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
        self.logs_button = SideBarButton("Logs")
        self.attackers_button = SideBarButton("Attackers")
        self.services_button = SideBarButton("Services")
        self.settings_button = SideBarButton("Settings")

        self.sidebar_buttons = QButtonGroup(self)
        self.sidebar_buttons.setExclusive(True)

        buttons = (self.home_button, self.logs_button, self.attackers_button,self.services_button, self.settings_button)

        for index, button in enumerate(buttons):
            self.sidebar_buttons.addButton(button, index)
            sidebar_layout.addWidget(button)

        self.sidebar_buttons.idClicked.connect(self.pages.setCurrentIndex)
        self.home_button.setChecked(True)

        sidebar_layout.addStretch()

        layout.addWidget(sidebar)
        layout.addWidget(self.pages, 1)

    def update_tables(self):
        self.home_page.table.fill_table(load_event())
        self.logs_page.logs_table.fill_table(load_event())
        print("yes")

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

        self.total_attacks_card = self.create_home_card("Total Attacks", "0")
        self.attacks_today_card = self.create_home_card("Attacks today", "0")
        self.unique_ips_card = self.create_home_card("Unique IPs", "0")
        self.active_services_card = self.create_home_card("Active services", "0/4")
        self.last_attack_time_card = self.create_home_card("Last attack", "00:00:00")

        self.table = EventTable(True)
        self.table.fill_table(load_event())

        grid.addWidget(label, 0, 0, 1, 3)
        grid.addWidget(self.total_attacks_card, 1, 0)
        grid.addWidget(self.attacks_today_card, 1, 1)
        grid.addWidget(self.last_attack_time_card, 1, 2)
        grid.addWidget(self.unique_ips_card, 1, 3)
        grid.addWidget(self.active_services_card, 1, 4)
        grid.addWidget(self.table, 2, 0, 1, 5)

    def create_home_card(self, title, value):
        card = CardFrame()

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)

        value_label = QLabel(value)
        value_label.setStyleSheet("font-size: 32px; font-weight: 600;")

        card.layout.addWidget(title_label)
        card.layout.addWidget(value_label)

        return card

class EventTable(QFrame):
    def __init__(self, header = None):
        super().__init__()

        self.current_page = 0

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

        if header:
            label = QLabel("Latest events")
            label.setStyleSheet("""
                QLabel {
                    font-size: 16px;
                    font-weight: 600;
                }
            """)

            layout.addWidget(label)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Time", "IP", "Service", "Attempt"))
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QTableWidget.SelectionMode.NoSelection)
        self.table.verticalHeader().setDefaultSectionSize(40)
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

        horizontal_header = self.table.horizontalHeader()
        horizontal_header.setStyleSheet("""
            QHeaderView {
                background-color: #141416;
            }
            
            QHeaderView::section {
                background-color: transparent;
                color: #9a9aa0;
                border: none;
                border-bottom: 1px solid #26262a;
                padding: 8px;
                font-weight: 600;
            }          
        """)
        horizontal_header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        horizontal_header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        layout.addWidget(self.table)

        if not header:
            prev_button = QPushButton("←")
            prev_button.setFixedSize(50, 30)
            prev_button.setCursor(Qt.CursorShape.PointingHandCursor)
            prev_button.setStyleSheet("""
                QPushButton {
                    background-color: #26262a;
                    color: white;
                    border: 1px solid transparent;
                    border-radius: 8px;
                    font-size: 16px;
                }
                
                QPushButton:hover {
                    background-color: #303034;
                    border-color: #b4b4b8;
                }
                
                QPushButton:pressed {
                    background-color: #1c1c1f;
                }
            """)
            prev_button.clicked.connect(self.prev_page)

            next_button = QPushButton("→")
            next_button.setFixedSize(50, 30)
            next_button.setCursor(Qt.CursorShape.PointingHandCursor)
            next_button.setStyleSheet("""
                QPushButton {
                    background-color: #26262a;
                    color: white;
                    border: 1px solid transparent;
                    border-radius: 8px;
                    font-size: 16px;
                }

                QPushButton:hover {
                    background-color: #303034;
                    border-color: #b4b4b8;
                }

                QPushButton:pressed {
                    background-color: #1c1c1f;
                }
            """)
            next_button.clicked.connect(self.next_page)

            self.page_label = QLabel("Page 1")
            self.page_label.setStyleSheet("color: #9a9aa0;")

            pager_layout = QHBoxLayout()

            pager_layout.addWidget(prev_button)
            pager_layout.addSpacing(10)
            pager_layout.addWidget(next_button)
            pager_layout.addSpacing(10)
            pager_layout.addWidget(self.page_label)
            pager_layout.addStretch()

            layout.addLayout(pager_layout)

    def fill_table(self, event_list):
        self.table.setRowCount(len(event_list))

        for row, event in enumerate(event_list):
            self.table.setItem(row, 0, QTableWidgetItem(event[1]))
            self.table.setItem(row, 1, QTableWidgetItem(event[2]))
            self.table.setItem(row, 2, QTableWidgetItem(event[3]))
            self.table.setItem(row, 3, QTableWidgetItem(str(event[5])))

    # --- add page cant go below 1, update sql if there is one more row, disable page buttons

    def next_page(self):
        self.current_page += 1
        event_list = load_event(self.current_page * 10)
        self.fill_table(event_list)

    def prev_page(self):
        self.current_page -= 1
        event_list = load_event(self.current_page * 10)
        self.fill_table(event_list)

class LogsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QGridLayout(self)
        self.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        label = QLabel("Logs")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        search_input = QLineEdit()
        search_input.setPlaceholderText("Search...")
        search_input.setStyleSheet("""
            QLineEdit {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 8px;
                padding: 10px 12px;
                color: #e8e8ea;
            }
                
            QLineEdit:focus {
                border-color: #b4b4b8;
            }
        """)

        service_filter = QComboBox()
        service_filter.addItems(["All services", "SSH", "HTTP", "FTP", "Telnet"])
        service_filter.setStyleSheet("""
            QComboBox {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 8px;
                padding: 10px 12px;
                color: #e8e8ea; 
            }
            
            QComboBox:focus {
               border-color: #b4b4b8;
            } 
        """)

        export_button = QPushButton("Export")
        export_button.setStyleSheet("""
            QPushButton {
                background-color: #26262a;
                color: white;
                border: 1px solid transparent;
                border-radius: 8px;
                padding: 10px 16px;
            }
            
            QPushButton:hover {
                background-color: #303034;
            }
        """)

        self.logs_table = EventTable()
        self.logs_table.fill_table(load_event())

        layout.addWidget(label, 0, 0)
        layout.addWidget(search_input, 1, 0)
        layout.addWidget(service_filter, 1, 1)
        layout.addWidget(export_button, 1, 2)
        layout.addWidget(self.logs_table, 2, 0, 1, 3)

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

        self.database_path = None

        layout = QGridLayout(self)
        self.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        label = QLabel("Settings")
        label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: 600;
            }
        """)

        storage_card = self.create_settings_card("Storage")

        database_path_label = QLabel("Database path:")
        database_path_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 400;
            }
        """)

        self.database_path_input = QLineEdit("Database not found.")
        self.database_path_input.setReadOnly(True)
        self.database_path_input.setFixedWidth(260)
        self.database_path_input.setStyleSheet("""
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

        database_path_layout = QHBoxLayout()
        database_path_layout.addWidget(database_path_label)
        database_path_layout.addWidget(self.database_path_input)

        storage_card.layout.addLayout(database_path_layout)

        database_size_layout = QHBoxLayout()

        database_size_label = QLabel("Database size:")
        database_size_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 400;
            }
        """)

        self.database_size_value_label = QLabel("O B")
        self.database_size_value_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 500;
            }
        """)

        database_size_layout.addWidget(database_size_label)
        database_size_layout.addWidget(self.database_size_value_label)

        storage_card.layout.addLayout(database_size_layout)

        open_database_folder_button = QPushButton("Open database folder...")
        open_database_folder_button.clicked.connect(lambda: self.open_folder())
        open_database_folder_button.setStyleSheet("""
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
        """)

        storage_card.layout.addWidget(open_database_folder_button)

        layout.addWidget(label, 0, 0, 1, 2)
        layout.addWidget(storage_card, 1, 1, 1, 1)
        layout.setRowStretch(2, 2)

        self.check_database()

    def create_settings_card(self, title):
        card_layout = CardFrame()

        label = QLabel(title)
        label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 600;
            }
        """)

        card_layout.layout.addWidget(label)
        return card_layout

    def check_database(self):
        database_path = get_database_path()
        if os.path.exists(database_path):
            self.set_database_size()
            self.database_path_input.setText(database_path)
            self.database_path = os.path.dirname(database_path)

    def open_folder(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(self.database_path))

    def set_database_size(self):
        self.database_size_value_label.setText(get_database_size())

class ServicesPage(QWidget):
    def __init__(self, notifier):
        super().__init__()

        self.notifier = notifier

        self.fake_http = FakeHttp(self.notifier)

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

        self.http_card = self.create_service_card("HTTP", "8080", "testbanner", self.button_clicked)
        self.ssh_card = self.create_service_card("SSH", "2222", "testbanner", None)
        self.ftp_card = self.create_service_card("FTP", "2121", "testbanner", None)
        self.telnet_card = self.create_service_card("Telnet", "2323", "testbanner", None)

        layout.addWidget(label, 0, 0, 1, 4)
        layout.addWidget(self.http_card, 1, 0)
        layout.addWidget(self.ssh_card, 1, 1)
        layout.addWidget(self.ftp_card, 1, 2)
        layout.addWidget(self.telnet_card, 2, 0)
        layout.setRowStretch(4, 1)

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

    def create_service_card(self, title, port, banner, run_service):
        card_layout = CardFrame()

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 600;
            }
        """)

        status_dot = QLabel()
        status_dot.setPixmap(
            QPixmap(f"{get_asset_path()}/status_dot_stopped.png").scaled(11, 11, Qt.AspectRatioMode.KeepAspectRatio,
                                                                         Qt.TransformationMode.SmoothTransformation))

        status_label = QLabel("Status")
        status_label.setStyleSheet("color: #9a9aa0;")

        card_layout.status_dot = status_dot
        card_layout.status_label = status_label

        header_layout = QHBoxLayout()
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(status_dot, alignment=Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(status_label, alignment=Qt.AlignmentFlag.AlignCenter)

        port_input = self.create_input("Port", port)
        banner_input = self.create_input("Banner", banner)

        connections_today = QLabel("Connections today")
        connections_today.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)
        last_connection_time = QLabel("Last:")
        last_connection_time.setStyleSheet("""
            QLabel {
                color: #9a9aa0;
            }
        """)

        stats_layout = QHBoxLayout()

        stats_layout.addWidget(connections_today)
        stats_layout.addStretch()
        stats_layout.addWidget(last_connection_time)

        #--- delete IF when all services are available ---
        if run_service:
            start_button = QPushButton("Start")
            start_button.setCheckable(True)
            start_button.clicked.connect(run_service)
        else:
            start_button = QPushButton("Unavailable")
            start_button.setCheckable(False)
            start_button.setDisabled(True)

        start_button.setStyleSheet("""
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
        """)

        card_layout.layout.addLayout(header_layout)
        card_layout.layout.addLayout(port_input)
        card_layout.layout.addLayout(banner_input)
        card_layout.layout.addLayout(stats_layout)
        card_layout.layout.addWidget(start_button)

        return card_layout

    def button_clicked(self, checked):
        button = self.sender()
        card = button.parentWidget()

        if checked:
            button.setText("Stop")
            self.fake_http.start_fake_http()
            card.status_label.setText("Running")
            card.status_dot.setPixmap(
                QPixmap(f"{get_asset_path()}/status_dot_running.png").scaled(11, 11, Qt.AspectRatioMode.KeepAspectRatio,
                                                                             Qt.TransformationMode.SmoothTransformation))

        else:
            button.setText("Start")
            self.fake_http.stop_fake_http()
            card.status_label.setText("Stopped")
            card.status_dot.setPixmap(QPixmap(f"{get_asset_path()}/status_dot_stopped.png").scaled(11, 11, Qt.AspectRatioMode.KeepAspectRatio,
                                                                                                   Qt.TransformationMode.SmoothTransformation))

        button.setDisabled(True)
        QTimer.singleShot(3000, button, lambda: button.setDisabled(False))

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

class CardFrame(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("service_card")
        self.setStyleSheet("""
            #service_card {
                background-color: #141416;
                border: 1px solid #26262a;
                border-radius: 12px;
            }
        """)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(20, 16, 20, 16)
        self.layout.setSpacing(10)