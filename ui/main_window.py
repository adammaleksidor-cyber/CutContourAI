from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFileDialog,
    QLabel,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QMessageBox,
)

from ui.control_panel import ControlPanel
from ai.image_processor import ImageProcessor


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("CutContour AI")
        self.resize(1200, 700)

        self.current_image = None

        # AI
        self.processor = ImageProcessor()

        # Główny widget
        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout()

        # Podgląd
        self.image_label = QLabel("Nie wybrano obrazu")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel{
                background:#202020;
                color:white;
                font-size:18px;
            }
        """)

        # Panel
        self.panel = ControlPanel()

        self.panel.open_button.clicked.connect(self.open_image)
        self.panel.generate_button.clicked.connect(self.generate_contour)

        layout.addWidget(self.image_label, 1)
        layout.addWidget(self.panel)

        central.setLayout(layout)

    def open_image(self):

        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Wybierz obraz",
            "",
            "Obrazy (*.png *.jpg *.jpeg *.bmp)"
        )

        if not file_name:
            return

        self.current_image = file_name

        pixmap = QPixmap(file_name)

        self.image_label.setPixmap(
            pixmap.scaled(
                self.image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
        )

    def generate_contour(self):

        if self.current_image is None:

            QMessageBox.warning(
                self,
                "Brak obrazu",
                "Najpierw otwórz obraz."
            )

            return

        results = self.processor.detect(self.current_image)

        QMessageBox.information(
            self,
            "AI",
            f"Model zwrócił {len(results)} wynik(ów)."
        )