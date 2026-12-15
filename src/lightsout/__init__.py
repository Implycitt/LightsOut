import sys

from lightsout.Window import Window
from PyQt6.QtWidgets import QApplication

def main() -> None:
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()