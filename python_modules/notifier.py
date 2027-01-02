from PySide6.QtCore import Signal, QObject

class Notifier(QObject):
    new_event_signal = Signal()