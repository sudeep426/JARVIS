import sys
import threading
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QHBoxLayout
from PySide6.QtCore import Qt
from agent import ask_openai, speak
import speech_recognition as sr


class JarvisWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("JARVIS")
        self.resize(900, 560)
        self.setStyleSheet("""
            QWidget {
                background: #07131d;
                color: #dfefff;
                font-family: 'Segoe UI';
            }
            QLabel {
                color: #bfe9ff;
            }
            QPushButton {
                background: #0d5faa;
                border: none;
                border-radius: 10px;
                padding: 12px 18px;
                color: white;
                font-weight: 600;
            }
            QPushButton:hover {
                background: #0b7fe4;
            }
            QTextEdit {
                background: rgba(15, 35, 47, 0.8);
                border: 1px solid #3d8bd6;
                border-radius: 10px;
                color: #dff6ff;
                padding: 12px;
            }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("JARVIS")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 32px; font-weight: 700; letter-spacing: 2px;")
        layout.addWidget(title)

        self.status = QLabel("Status: Listening for wake word...")
        self.status.setStyleSheet("font-size: 18px; color: #7fe0ff;")
        layout.addWidget(self.status)

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlainText("Ready.\nSay: 'Hey JARVIS ...'\n")
        layout.addWidget(self.output)

        actions = QHBoxLayout()
        self.start_btn = QPushButton("Start JARVIS")
        self.stop_btn = QPushButton("Stop")
        actions.addWidget(self.start_btn)
        actions.addWidget(self.stop_btn)
        layout.addLayout(actions)

        self.start_btn.clicked.connect(self.start_jarvis)
        self.stop_btn.clicked.connect(self.stop_jarvis)

        self.running = False
        self.thread = None

    def start_jarvis(self):
        if self.running:
            return

        self.running = True
        self.status.setText("Status: Active")
        self.output.append("JARVIS engine started.")
        self.thread = threading.Thread(target=self.voice_loop, daemon=True)
        self.thread.start()

    def stop_jarvis(self):
        self.running = False
        self.status.setText("Status: Stopped")
        self.output.append("JARVIS stopped.")

    def voice_loop(self):
        while self.running:
            try:
                recognizer = sr.Recognizer()
                microphone = sr.Microphone()
                with microphone as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                try:
                    text = recognizer.recognize_google(audio).lower()
                    self.output.append(f"You said: {text}")
                    if "jarvis" in text:
                        self.output.append("Wake word detected.")
                        self.status.setText("Status: Listening for command")
                        try:
                            with microphone as source:
                                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                                command_audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
                            command_text = recognizer.recognize_google(command_audio)
                            self.output.append(f"Command: {command_text}")
                            response = ask_openai(command_text)
                            self.output.append(f"JARVIS: {response}")
                            speak(response)
                        except Exception as exc:
                            self.output.append(f"Voice command failed: {exc}")
                except Exception:
                    pass
            except Exception as exc:
                self.output.append(f"Error: {exc}")
                break


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JarvisWindow()
    window.show()
    sys.exit(app.exec())
