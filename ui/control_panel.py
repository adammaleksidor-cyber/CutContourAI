from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QDoubleSpinBox,
    QSlider,
    QFrame,
)


class ControlPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(280)

        self.setStyleSheet("""
            QWidget{
                background:#2b2b2b;
                color:white;
                font-size:11pt;
            }

            QPushButton{
                background:#3b82f6;
                border:none;
                padding:10px;
                border-radius:6px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#2563eb;
            }

            QDoubleSpinBox{
                padding:5px;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("PARAMETRY")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size:18pt;
            font-weight:bold;
        """)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)

        offset_label = QLabel("Offset (mm)")
        self.offset = QDoubleSpinBox()
        self.offset.setRange(0,20)
        self.offset.setValue(2.0)

        smooth_label = QLabel("Wygładzenie")

        self.smooth = QSlider(Qt.Horizontal)
        self.smooth.setRange(0,100)
        self.smooth.setValue(80)

        self.open_button = QPushButton("Otwórz obraz")

        self.generate_button = QPushButton("Generuj CutContour")

        layout.addWidget(title)
        layout.addWidget(line)

        layout.addSpacing(10)

        layout.addWidget(offset_label)
        layout.addWidget(self.offset)

        layout.addSpacing(20)

        layout.addWidget(smooth_label)
        layout.addWidget(self.smooth)

        layout.addStretch()

        layout.addWidget(self.open_button)
        layout.addWidget(self.generate_button)

        self.setLayout(layout)