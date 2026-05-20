import sys
import json
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ui_notes_window import Ui_MainWindow


class NotesApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.add.clicked.connect(self.add_note)
        self.ui.delete_2.clicked.connect(self.delete_note)

        self.ui.notes.setStyleSheet("""
            QListWidget::item {
                background: #3a3a3a;
                color: white;
                padding: 10px;
                margin: 6px;
                border-radius: 8px;
            }
        """)

        self.load_notes()

    def add_note(self):
        text = self.ui.note.toPlainText().strip()

        if text == "":
            QMessageBox.warning(self, "Warning", "Write a note first")
            return

        self.ui.notes.addItem(text)
        self.ui.note.clear()
        self.save_notes()

    def delete_note(self):
        row = self.ui.notes.currentRow()

        if row == -1:
            QMessageBox.warning(self, "Warning", "Select a note first")
            return

        self.ui.notes.takeItem(row)
        self.save_notes()

    def save_notes(self):
        data = []

        for i in range(self.ui.notes.count()):
            data.append(self.ui.notes.item(i).text())

        with open("notes.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False)

    def load_notes(self):
        try:
            with open("notes.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            for note in data:
                self.ui.notes.addItem(note)

        except FileNotFoundError:
            pass


app = QApplication(sys.argv)
window = NotesApp()
window.show()
sys.exit(app.exec())