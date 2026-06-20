import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)


rates = {
    "USD": 1,
    "EUR": 1.2,
    "KGS": 87
}


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
            QWidget {
                font-family: Arial;
                font-size: 14px;
            }

            QLabel {
                font-weight: bold;
            }

            QLineEdit {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
            }

            QPushButton {
                padding: 8px 16px;
                background-color: #0078d4;
                color: white;
                border: none;
                border-radius: 4px;
            }

            QPushButton:hover {
                background-color: #005a9e;
            }

            QPushButton:pressed {
                background-color: #004578;
            }
        """)

        self.setWindowTitle("Конвертер валют")
        self.resize(400, 300)

        layout = QVBoxLayout()

        title = QLabel("Введите сумму (USD):")

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Сумма")

        self.kgs_btn = QPushButton("Конвертировать в KGS")
        self.eur_btn = QPushButton("Конвертировать в EUR")
        self.clear_btn = QPushButton("Очистить")

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.kgs_btn)
        buttons_layout.addWidget(self.eur_btn)
        buttons_layout.addWidget(self.clear_btn)

        self.result_label = QLabel("")

        layout.addWidget(title)
        layout.addWidget(self.input_field)
        layout.addLayout(buttons_layout)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

        self.kgs_btn.clicked.connect(self.convert_to_kgs)
        self.eur_btn.clicked.connect(self.convert_to_eur)
        self.clear_btn.clicked.connect(self.clear_fields)

    def convert_to_kgs(self):
        try:
            amount = float(self.input_field.text())
        except ValueError:
            QMessageBox.critical(
                self,
                "Ошибка",
                "Введено некорректное значение. Пожалуйста, введите число."
            )
            return

        result = amount * (rates["KGS"] / rates["USD"])
        self.result_label.setText(f"Результат: {result:.2f} KGS")

    def convert_to_eur(self):
        try:
            amount = float(self.input_field.text())
        except ValueError:
            QMessageBox.critical(
                self,
                "Ошибка",
                "Введено некорректное значение. Пожалуйста, введите число."
            )
            return

        result = amount * (rates["EUR"] / rates["USD"])
        self.result_label.setText(f"Результат: {result:.2f} EUR")

    def clear_fields(self):
        self.input_field.clear()
        self.result_label.clear()


app = QApplication(sys.argv)

window = Window()
window.show()

sys.exit(app.exec())
