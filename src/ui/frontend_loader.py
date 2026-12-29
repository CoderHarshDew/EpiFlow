from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QTextEdit, QPushButton
import sys
from pathlib import Path
from src.core.utils import to_camel_case

app = QApplication(sys.argv)
loader = QUiLoader()
UIS_DIR = Path("templates/ui")

INPUT_FIELDS = [
    "Height", "Width", "Citizen Count", "Hospital Count", "Supply Vehicle Count",
    "Max House Capacity", "Max Hospital Capacity"
]

def load_uis():
    main_win = loader.load(UIS_DIR / "main_win.ui")
    side_bar = loader.load(UIS_DIR / "side_bar.ui")

    return main_win, side_bar

def mk_input_fields(side_bar):
    input_fields = dict()

    for input_field in INPUT_FIELDS:
        t = to_camel_case(input_field)
        w = loader.load(UIS_DIR / "input_item.ui")

        w.setObjectName(t)
        label = w.findChild(QLabel, 'label')
        label.setObjectName(t + "Label")
        label.setText(input_field)
        input_box = w.findChild(QTextEdit, 'input')
        input_box.setObjectName(t + 'Input')

        input_fields[t] = w

        side_bar.findChild(QWidget, t).layout().addWidget(w)

    return input_fields, side_bar

def submit(input_fields):
    arguments = dict()
    for input_field in input_fields.values():
        t = input_field.objectName()
        val = input_field.findChild(QTextEdit, t + "Input").toPlainText()
        arguments[t] = val
        print(val)

    print("submitted")


def load_frontend():
    main_win, side_bar = load_uis()

    slot_side_bar = main_win.findChild(QWidget, "sideBar")
    input_fields, side_bar = mk_input_fields(side_bar)
    submit_btn = side_bar.findChild(QPushButton, "submitBtn")
    submit_btn.clicked.connect(lambda: submit(input_fields))

    slot_side_bar.layout().addWidget(side_bar)

    main_win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    UIS_DIR = Path("../../templates/ui")
    load_frontend()