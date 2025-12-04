import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QComboBox, QPushButton, QVBoxLayout, QMessageBox

class CalculatorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Simple Calculator")

        # Create layout
        layout = QVBoxLayout()

        # Create and add input fields and labels
        self.label1 = QLabel("Enter first number:")
        layout.addWidget(self.label1)

        self.entry1 = QLineEdit()
        layout.addWidget(self.entry1)

        self.label2 = QLabel("Enter second number:")
        layout.addWidget(self.label2)

        self.entry2 = QLineEdit()
        layout.addWidget(self.entry2)

        # Create and add dropdown menu
        self.operation_menu = QComboBox()
        self.operation_menu.addItems(["Add", "Subtract"])
        layout.addWidget(self.operation_menu)

        # Create and add the button
        self.calculate_button = QPushButton("Calculate")
        self.calculate_button.clicked.connect(self.calculate)
        layout.addWidget(self.calculate_button)

        # Set the layout
        self.setLayout(layout)

    def calculate(self):
        try:
            num1 = float(self.entry1.text())
            num2 = float(self.entry2.text())
            operation = self.operation_menu.currentText()

            if operation == "Add":
                result = num1 + num2
            elif operation == "Subtract":
                result = num1 - num2
            else:
                raise ValueError("Invalid operation")

            QMessageBox.information(self, "Result", f"The result is: {result}")
        except ValueError:
            QMessageBox.critical(self, "Error", "Please enter valid numbers")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    calculator = CalculatorApp()
    calculator.show()
    sys.exit(app.exec_())