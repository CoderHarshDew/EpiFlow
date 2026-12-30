from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QTextEdit, QPushButton
import sys
from pathlib import Path
from src.core.utils import to_camel_case
from src.simulation.model import EpiFlowModel
from src.ui.filters import MultiTextFilter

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

def submit(input_fields, input_feedback_label):
    arguments = dict()
    for input_field in input_fields.values():
        t = input_field.objectName()
        val = input_field.findChild(QTextEdit, t + "Input").toPlainText()
        if val.isdigit():
            arguments[t] = int(val)
        else:
            msg = f"Invalid Input for {input_field.findChild(QLabel, t + 'Label').text()}, needs int provided: {val}"
            input_feedback_label.setText(msg)
            return
    model = EpiFlowModel(**arguments)
    model.display_grid()

def toggle_sidebar(obj, btn):
    if obj.isHidden():
        obj.show()
        btn.setText("<")
    else:
        obj.hide()
        btn.setText(">")


def load_frontend():
    main_win, side_bar = load_uis()

    slot_side_bar = main_win.findChild(QWidget, "sideBar")
    input_fields, side_bar = mk_input_fields(side_bar)
    input_feedback_label = side_bar.findChild(QLabel, "inputFeedback")
    submit_btn = side_bar.findChild(QPushButton, "submitBtn")
    submit_btn.clicked.connect(lambda: submit(input_fields, input_feedback_label))
    sidebar_btn = main_win.findChild(QWidget, 'titleBar').findChild(QPushButton, 'sideBarBtn')
    sidebar_btn.clicked.connect(lambda: toggle_sidebar(side_bar, sidebar_btn))

    key_filter = MultiTextFilter(submit_btn.click, parent=main_win)

    for input_field in input_fields.values():
        t = input_field.objectName()
        input_box = input_field.findChild(QTextEdit, t + "Input")
        input_box.installEventFilter(key_filter)



    slot_side_bar.layout().addWidget(side_bar)

    main_win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    UIS_DIR = Path("../../templates/ui")
    load_frontend()