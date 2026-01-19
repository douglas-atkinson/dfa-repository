import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QRadioButton,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QButtonGroup,
)

from dfa_model import DFASimulator, DFA_MACHINES
# =========================
# UI (View/Controller)
# =========================

# RULE: Model code must not import UI
# RULE: UI code can call the model, but never duplicate transition logic.

class DFASimulatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DFA Simulator")
        self.setGeometry(200, 200, 400, 350)
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        layout = QVBoxLayout()

        title = QLabel("DFA Simulator")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(title)

        self.button_group = QButtonGroup(self)

        options = [
            "Odd ones / Even zeros",
            "Even ones / Odd zeros",
            "Even ones / Even zeros",
            "Odd ones / Odd zeros",
        ]

        for i, text in enumerate(options):
            rb = QRadioButton(text)
            self.button_group.addButton(rb, i)
            layout.addWidget(rb)

        self.input_label = QLabel("Enter a string:")
        layout.addWidget(self.input_label)

        self.input_field = QLineEdit()
        layout.addWidget(self.input_field)

        run_button = QPushButton("Run DFA")
        run_button.clicked.connect(self.run_dfa)
        layout.addWidget(run_button)

        central.setLayout(layout)
        self.setCentralWidget(central)

    def run_dfa(self):
        option = self.button_group.checkedId()
        string = self.input_field.text()

        if option == -1:
            QMessageBox.information(self, "Error", "Please select a DFA option")
            return

        machine = DFA_MACHINES[option]

        sim = DFASimulator(
            transitions=machine["transitions"],
            start_state=machine["start_state"],
            accept_states=machine["accept_states"],
        )

        sim.reset(string)
        sim.run_to_halt()

        if sim.is_accepting():
            QMessageBox.information(
                self, "Result", f"The string '{string}' is accepted."
            )
        else:
            QMessageBox.information(
                self, "Result", f"The string '{string}' is not accepted."
            )


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = DFASimulatorApp()
    window.show()
    sys.exit(app.exec_())