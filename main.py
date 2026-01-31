from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QGridLayout, QLineEdit, QWidget
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from pathlib import Path
import sys
import math
import os

home = Path(__file__).resolve().parents[2]
logo = home/ "Pictures" / "Stekom_asset" / "download.png"

if  os.path.exists(str(logo)) == False:
    logo = Path(__file__).resolve() / "asset" / "download.png"

print(f"{logo}")

class calculator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Java")
        self.setFixedSize(350, 400)
        self.setWindowIcon(QIcon(str(logo)))
        self.opr_text = ""
        self.display_text = ""
        self.sqrt = False

        self.initUi()

    def initUi(self):
        central = QWidget()
        self.setCentralWidget(central)

        self.grid = QGridLayout()
        central.setLayout(self.grid)

        self.createButtons()
        self.createDisplay()

    def createDisplay(self):
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(50)
        self.grid.addWidget(self.display, 0, 0, 1, 5)

    def createButtons(self):
        buttons = [
            ('C', 1, 0), ('(', 1, 1), (')', 1, 2), ('mod', 1, 3), ('π', 1, 4),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('÷', 2, 3), ('√', 2, 4),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('x', 3, 3), ('²', 3, 4),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('%', 5, 2), ('+', 5, 3),
            ('=', 4, 4, 2, 1)
        ]
        for data in buttons:
            btn = QPushButton(data[0])
            btn.setFixedSize(60, 60)
            btn.clicked.connect(self.on_button_clicked)

            if len(data) == 3:
                self.grid.addWidget(btn, data[1], data[2])
            else:
                self.grid.addWidget(btn, data[1], data[2], data[3], data[4])
                if data[0] == '=':
                    btn.setMaximumSize(60, 130)

    def converter_opr(self, text):
            phi = math.pi
            text = text.translate(str.maketrans({
                'x': '*',
                '÷': '/'
                # '%': '/100'                
            }))
            text = text.replace('π', f"{phi:.2f}")
            text = text.replace('²', '**2')
            # text = text.replace('√', '**0.5')
            return text

    def on_button_clicked(self):
        btn = self.sender().text()

        if btn.lower() == 'c':
            self.opr_text = ''
            self.display_text = ''
            self.display.clear()
            return

        if btn == '√':
            self.display_text += '√'
            self.display.setText(self.display_text)
            self.opr_text += '('
            self.sqrt = True
            return

        if btn in '+-x÷':
            if self.sqrt:
                self.opr_text += ')**0.5'
                self.sqrt = False
                
            self.opr_text += btn
            self.display_text += btn
            self.display.setText(self.display_text)
            return
        elif btn == 'mod':
            if self.sqrt:
                self.opr_text += ')**0.5'
                self.sqrt = False

            self.opr_text += '%'
            self.display_text += 'mod'
            self.display.setText(self.display_text)
            return
        elif btn == '%':
            if self.display_text:
                self.opr_text += '/100'
                self.display_text += '%'
                self.display.setText(self.display_text)
            return

        if btn == '=':
            try:
                if self.sqrt:
                    self.opr_text += ')**0.5'
                    self.sqrt = False

                opr = self.converter_opr(self.opr_text)
                hsl = eval(opr)

                self.display_text = str(hsl)
                self.opr_text = str(hsl)
                self.display.setText(self.display_text)
                return
            except Exception:
                return self.display.setText('Error')

        self.opr_text += btn
        self.display_text += btn
        self.display.setText(self.display_text)


def main():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(logo)))

    window = calculator()

    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()