import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton
)


class TemperatureConverter(QWidget):
    """
    A simple application to convert Celsius to Fahrenheit.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temperature Converter")
        self.init_ui()
        self.setup_connections()

    def init_ui(self):
        """Initializes all widgets and the main layout."""
        self.layout = QVBoxLayout()

        self.temp_label = QLabel('Enter Temperature in Celsius (°C):')
        self.celsius_input = QLineEdit()
        self.convert_button = QPushButton('Convert to Fahrenheit')
        self.result_label = QLabel('Result will appear here.')

        self.layout.addWidget(self.temp_label)
        self.layout.addWidget(self.celsius_input)
        self.layout.addWidget(self.convert_button)
        self.layout.addWidget(self.result_label)

        self.setLayout(self.layout)

    def setup_connections(self):
        """Connects signals to slots (event handlers)."""
        # Connect the button's clicked signal to the function (without parentheses!)
        self.convert_button.clicked.connect(self.convert_temperature)

    def convert_temperature(self):
        """Converts the Celsius input to Fahrenheit and updates the result label."""
        try:
            celsius_str = self.celsius_input.text()
            # Attempt to convert the input to a float
            celsius = float(celsius_str)
            # Fahrenheit formula: F = (C * 9/5) + 32
            fahrenheit = (celsius * 9/5) + 32
            
            # Update the result label with the calculated value
            self.result_label.setText(
                f'{celsius:.2f} °C is equal to {fahrenheit:.2f} °F'
            )
        except ValueError:
            # Handle non-numeric input gracefully
            self.result_label.setText('Error: Please enter a valid number.')
        except Exception as e:
            # Catch any other unexpected errors
            self.result_label.setText(f'An unexpected error occurred: {e}')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TemperatureConverter()
    window.show()
    # Start the PyQt event loop
    sys.exit(app.exec())