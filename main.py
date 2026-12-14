import sys
import math
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QGridLayout,
    QTabWidget,
    QWidget,
    QMainWindow,
    QComboBox,
)


class Calculator(QWidget):

    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()

        self.label = QLabel("Калькулятор")
        self.layout.addWidget(self.label)

        # Поле вывода (только для чтения)
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setPlaceholderText("0")
        self.layout.addWidget(self.display)

        # Сетка кнопок как в примере
        buttons = (
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("0", ".", "C", "+"),
        )

        self.buttons_grid = QGridLayout()
        for row in range(len(buttons)):
            for col in range(len(buttons[row])):
                text = buttons[row][col]
                btn = QPushButton(text)
                btn.clicked.connect(lambda _, t=text: self.on_click(t))
                self.buttons_grid.addWidget(btn, row, col)

        self.layout.addLayout(self.buttons_grid)

        self.equal_button = QPushButton("=")
        self.equal_button.clicked.connect(self.calculate)
        self.layout.addWidget(self.equal_button)

        self.setLayout(self.layout)

    def on_click(self, text):
        data = self.display.text()
        if text == "C":
            self.display.setText("")
        elif data == "Ошибка":
            self.display.setText(text)
        else:
            self.display.setText(data + text)

    def calculate(self):
        try:
            data = self.display.text()
            self.display.setText(str(eval(data)))
        except BaseException:
            self.display.setText("Ошибка")


class Valutes(QWidget):

    def __init__(self):
        super().__init__()

        # Курсы валют к рублю
        self.rates = {
            "USD": 90.0,
            "EUR": 98.0,
            "RUB": 1.0,
        }

        self.layout = QVBoxLayout()

        self.label = QLabel("Валюты")
        self.layout.addWidget(self.label)

        self.amount_field = QLineEdit()
        self.amount_field.setPlaceholderText("Сумма")
        self.layout.addWidget(self.amount_field)

        self.layout.addWidget(QLabel("Из:"))
        self.from_combo = QComboBox()
        self.from_combo.addItems(self.rates.keys())
        self.from_combo.setCurrentText("USD")
        self.layout.addWidget(self.from_combo)

        self.layout.addWidget(QLabel("В:"))
        self.to_combo = QComboBox()
        self.to_combo.addItems(self.rates.keys())
        self.to_combo.setCurrentText("RUB")
        self.layout.addWidget(self.to_combo)

        self.convert_button = QPushButton("Конвертировать")
        self.convert_button.clicked.connect(self.convert)
        self.layout.addWidget(self.convert_button)

        self.result_field = QLineEdit()
        self.result_field.setReadOnly(True)
        self.result_field.setPlaceholderText("Результат")
        self.layout.addWidget(self.result_field)

        self.setLayout(self.layout)

    def convert(self):
        try:
            amount = float(self.amount_field.text())
            frm = self.from_combo.currentText()
            to = self.to_combo.currentText()
            # Сначала переводим в рубли, потом из рублей в нужную валюту
            result = amount * self.rates[frm] / self.rates[to]
            self.result_field.setText(f"{result:.2f} {to}")
        except ValueError:
            self.result_field.setText("Ошибка ввода")


class SinCos(QWidget):

    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()

        self.label = QLabel("sincos")
        self.layout.addWidget(self.label)

        self.angle_field = QLineEdit()
        self.angle_field.setPlaceholderText("Угол в градусах")
        self.layout.addWidget(self.angle_field)

        self.calc_button = QPushButton("Рассчитать")
        self.calc_button.clicked.connect(self.calculate)
        self.layout.addWidget(self.calc_button)

        self.sin_label = QLabel("sin = ")
        self.cos_label = QLabel("cos = ")
        self.layout.addWidget(self.sin_label)
        self.layout.addWidget(self.cos_label)

        self.setLayout(self.layout)

    def calculate(self):
        try:
            angle = float(self.angle_field.text())
            rad = math.radians(angle)
            self.sin_label.setText(f"sin = {math.sin(rad):.4f}")
            self.cos_label.setText(f"cos = {math.cos(rad):.4f}")
        except ValueError:
            self.sin_label.setText("Ошибка ввода")
            self.cos_label.setText("Ошибка ввода")


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор")
        self.setGeometry(100, 100, 300, 500)

        self.tabs = QTabWidget()
        self.tabs.addTab(Calculator(), "Обычный калькулятор")
        self.tabs.addTab(Valutes(), "Конвертер валют")
        self.tabs.addTab(SinCos(), "sincos")

        self.setCentralWidget(self.tabs)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())