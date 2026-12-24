from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QSharedMemory
from python_modules.home_screen import DefaultPage
import sys

shared_memory = QSharedMemory("DarkHook")

def main():
    if not shared_memory.create(1):
        sys.exit(0)

    app = QApplication()
    window = DefaultPage()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()