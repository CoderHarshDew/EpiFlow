from PySide6.QtCore import QObject, Qt
from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QWidget

class MultiTextFilter(QObject):

    def __init__(self, submit_callback, parent=None):
        super().__init__()
        self.submit = submit_callback

    def eventFilter(self, obj, event):
        if isinstance(event, QKeyEvent) and event.type() == QKeyEvent.Type.KeyPress:
            if event.key() in  (Qt.Key.Key_Tab, Qt.Key.Key_Backtab):
                if isinstance(obj, QWidget):
                    forward = event.key() == Qt.Key.Key_Tab and not (event.modifiers() & Qt.KeyboardModifier.ShiftModifier)
                    obj.window().focusNextPrevChild(forward)
                    return True

            if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                if not (event.modifiers() & Qt.KeyboardModifier.ShiftModifier):
                    self.submit()
                    return True

        return super().eventFilter(obj, event)