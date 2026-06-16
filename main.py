from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QLabel, QWidget, QGridLayout, \
    QGridLayout, QLineEdit, QPushButton, QMainWindow, QTableWidget, QTableWidgetItem,
    QDialog, QVBoxLayout, QComboBox)
import sys
from PyQt6.QtGui import QAction
import sqlite3



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")

        file_menu_item = self.menuBar().addMenu("&File")
        help_menu_item = self.menuBar().addMenu("&Help")

        add_student_action = QAction("Add student", self)
        add_student_action.triggered.connect(self.insert)
        file_menu_item.addAction(add_student_action)

        about_action = QAction("About", self)
        help_menu_item.addAction(about_action)

        self.tabel = QTableWidget()
        self.tabel.setColumnCount(4)
        self.tabel.setHorizontalHeaderLabels(("Id", "Name", "Course","Mobile"))
        self.tabel.verticalHeader().setVisible(False)
        self.setCentralWidget(self.tabel)

    def load_data(self):
        connection = sqlite3.connect("database.db")
        result = connection.execute("SELECT * FROM students")
        self.tabel.setRowCount(0)
        for row_number, row_data in enumerate(result):
            self.tabel.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                print(row_data)
                self.tabel.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        connection.close()

    def insert(self):
        dialog = InsertDialog()
        dialog.exec()

class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(" insert student data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        # add student name
        self.student_name = QLineEdit()
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        # Add combo box of courses
        self.course_name = QComboBox()
        self.courses = ["M1", "Physics", "C", "English"]
        self.course_name.addItems(self.courses)
        layout.addWidget(self.course_name)

        #Add mobile number
        self.Mobile_number = QLineEdit()
        self.Mobile_number.setPlaceholderText("Mobile_number")
        layout.addWidget(self.Mobile_number)

        #add submit button
        button = QPushButton("submit")
        button.clicked.connect(self.add_student)
        layout.addWidget(button)

        self.setLayout(layout)
    def add_student(self):
        name = self.student_name.text()
        course = self.course_name.itemText(self.course_name.currentIndex())
        mobile_number =self.Mobile_number.text()
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students (name, course, mobile_number) VALUES(?, ?, ?)",
                       (name, course, mobile_number))
        connection.commit()
        cursor.close()
        connection.close()
        self.accept()
        main_window.load_data()

app = QApplication(sys.argv)
main_window = MainWindow()
main_window.load_data()
main_window.show()
sys.exit(app.exec())