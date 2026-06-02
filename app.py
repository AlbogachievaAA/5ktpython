import sys
import requests
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QLabel, QLineEdit, QPushButton, QComboBox, QMessageBox
)

class ConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setFixedSize(400, 300)
        self.init_ui()
        self.load_currencies()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Введите сумму")
        
        self.from_combo = QComboBox()
        self.to_combo = QComboBox()
        
        self.convert_btn = QPushButton("Конвертировать")
        self.convert_btn.clicked.connect(self.convert)
        
        self.result_label = QLabel("Результат появится здесь")
        self.result_label.setStyleSheet("font-size: 16px; padding: 10px;")
        self.result_label.setWordWrap(True)
        
        grid = QGridLayout()
        grid.addWidget(QLabel("Сумма:"), 0, 0)
        grid.addWidget(self.amount_input, 0, 1)
        grid.addWidget(QLabel("Из:"), 1, 0)
        grid.addWidget(self.from_combo, 1, 1)
        grid.addWidget(QLabel("В:"), 2, 0)
        grid.addWidget(self.to_combo, 2, 1)
        
        layout.addLayout(grid)
        layout.addWidget(self.convert_btn)
        layout.addWidget(self.result_label)
        self.setLayout(layout)
    
    def load_currencies(self):
        try:
            response = requests.get("http://127.0.0.1:8000/currencies")
            if response.status_code == 200:
                currencies = response.json()["currencies"]
                self.from_combo.addItems(currencies)
                self.to_combo.addItems(currencies)
                if len(currencies) > 1:
                    self.to_combo.setCurrentIndex(1)
        except:
            QMessageBox.warning(self, "Ошибка", "Сервер не запущен")
    
    def convert(self):
        try:
            amount = float(self.amount_input.text())
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите число")
            return
        
        from_curr = self.from_combo.currentText()
        to_curr = self.to_combo.currentText()
        
        if not from_curr or not to_curr:
            return
        
        try:
            response = requests.get(
                "http://127.0.0.1:8000/convert",
                params={"amount": amount, "from_curr": from_curr, "to_curr": to_curr}
            )
            
            if response.status_code == 200:
                data = response.json()
                self.result_label.setText(
                    f"{data['amount']} {data['from']} = {data['result']} {data['to']}\n"
                    f"Курс: 1 {data['from']} = {data['rate']} {data['to']}"
                )
            else:
                self.result_label.setText(f"Ошибка: {response.json()['detail']}")
                
        except:
            self.result_label.setText("Нет связи с сервером")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ConverterApp()
    window.show()
    sys.exit(app.exec_())
