import sys
import threading
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QCheckBox, QFrame)
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QFont, QIntValidator

from mouse_mover import MouseMover

class MouseMoverApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mouse Mover")
        self.setFixedSize(400, 350)
        
        self.mover = MouseMover()
        self.countdown_time = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(30, 30, 30, 30)

        # Title
        title_label = QLabel("Mouse Mover")
        title_label.setObjectName("title")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        # Input Area
        input_layout = QHBoxLayout()
        self.time_input = QLineEdit()
        self.time_input.setPlaceholderText("60")
        self.time_input.setValidator(QIntValidator(1, 1440)) # Max 24 hours
        self.time_input.setFixedWidth(100)
        self.time_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        unit_label = QLabel("Minutes")
        
        input_layout.addStretch()
        input_layout.addWidget(self.time_input)
        input_layout.addWidget(unit_label)
        input_layout.addStretch()
        layout.addLayout(input_layout)

        # Options
        options_layout = QVBoxLayout()
        self.random_check = QCheckBox("Random Movement")
        self.awake_check = QCheckBox("Keep System Awake")
        self.awake_check.setChecked(True)
        
        # Center checkboxes
        options_center = QHBoxLayout()
        options_center.addStretch()
        options_v = QVBoxLayout()
        options_v.addWidget(self.random_check)
        options_v.addWidget(self.awake_check)
        options_center.addLayout(options_v)
        options_center.addStretch()
        
        layout.addLayout(options_center)

        # Status & Timer
        self.status_label = QLabel("Status: Inactive")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setObjectName("status_inactive")
        layout.addWidget(self.status_label)

        self.timer_label = QLabel("00:00:00")
        self.timer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.timer_label.setObjectName("timer")
        layout.addWidget(self.timer_label)

        # Controls
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("Start")
        self.start_btn.clicked.connect(self.start_mover)
        self.start_btn.setObjectName("start_btn")
        
        self.stop_btn = QPushButton("Stop")
        self.stop_btn.clicked.connect(self.stop_mover)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setObjectName("stop_btn")

        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        layout.addLayout(btn_layout)

        layout.addStretch()

    def apply_styles(self):
        # Dark theme style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
            }
            QLabel {
                color: #ffffff;
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
            }
            QLabel#title {
                font-size: 24px;
                font-weight: bold;
                color: #dddddd;
            }
            QLabel#timer {
                font-size: 28px;
                font-weight: bold;
                color: #00e5ff;
            }
            QLabel#status_inactive {
                color: #aaaaaa;
            }
            QLabel#status_active {
                color: #00e676;
                font-weight: bold;
            }
            QLineEdit {
                background-color: #3a3a3a;
                border: 1px solid #555555;
                border-radius: 5px;
                color: white;
                padding: 5px;
                font-size: 14px;
            }
            QCheckBox {
                color: #dddddd;
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 3px;
                border: 1px solid #555555;
                background-color: #3a3a3a;
            }
            QCheckBox::indicator:checked {
                background-color: #00e5ff;
                border-color: #00e5ff;
            }
            QPushButton {
                background-color: #444444;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #555555;
            }
            QPushButton#start_btn {
                background-color: #00796b;
            }
            QPushButton#start_btn:hover {
                background-color: #00897b;
            }
            QPushButton#start_btn:disabled {
                background-color: #2f4f4f;
                color: #888888;
            }
            QPushButton#stop_btn {
                background-color: #c62828;
            }
            QPushButton#stop_btn:hover {
                background-color: #d32f2f;
            }
            QPushButton#stop_btn:disabled {
                background-color: #5d2020;
                color: #888888;
            }
        """)

    def start_mover(self):
        try:
            mins_text = self.time_input.text()
            if not mins_text:
                mins_text = "60" # Default
            
            minutes = float(mins_text)
            if minutes <= 0:
                return 
        except ValueError:
            return 

        self.countdown_time = int(minutes * 60)
        
        self.mover.start_movement(
            duration_minutes=minutes, 
            random_movement=self.random_check.isChecked(),
            keep_awake=self.awake_check.isChecked()
        )

        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.time_input.setEnabled(False)
        self.status_label.setText("Status: Active")
        self.status_label.setObjectName("status_active")
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)
        
        self.timer.start(1000) # Update every second
        self.update_timer() # Initial update

    def stop_mover(self):
        self.mover.stop_movement()
        self.timer.stop()
        
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.time_input.setEnabled(True)
        self.status_label.setText("Status: Inactive")
        self.status_label.setObjectName("status_inactive")
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)
        self.timer_label.setText("00:00:00")

    def update_timer(self):
        # Sync with backend state if needed, but for now simple countdown is enough
        if not self.mover.running:
            self.stop_mover()
            return

        if self.countdown_time > 0:
            mins, secs = divmod(self.countdown_time, 60)
            hours, mins = divmod(mins, 60)
            self.timer_label.setText(f"{hours:02}:{mins:02}:{secs:02}")
            self.countdown_time -= 1
        else:
            self.stop_mover()

    def closeEvent(self, event):
        self.stop_mover()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MouseMoverApp()
    window.show()
    sys.exit(app.exec())
