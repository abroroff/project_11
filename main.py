from PyQt5.QtWidgets import *

from add import AddWindow
from points import PointsWindow
from grades import GradesWindow

class First_Window(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main = QVBoxLayout()

        self.lbl = QLabel("    HEMIS")
        self.btn_add = QPushButton("Add")
        self.btn_add.clicked.connect(self.Add_data)
        self.btn_point = QPushButton("Points")
        self.btn_point.clicked.connect(self.Points)
        self.btn_grade = QPushButton("Grades")
        self.btn_grade.clicked.connect(self.Grades)
        self.btn_exit = QPushButton("Exit")
        self.btn_exit.clicked.connect(self.close)

        self.v_main.addWidget(self.lbl)
        self.v_main.addWidget(self.btn_add)
        self.v_main.addWidget(self.btn_point)
        self.v_main.addWidget(self.btn_grade)
        self.v_main.addWidget(self.btn_exit)

        self.setLayout(self.v_main)

    def Add_data(self):
        self.hide()
        self.window_add = AddWindow(self)
        self.window_add.show()

    def Points(self):
        self.hide()
        self.window_point = PointsWindow(self)
        self.window_point.show()

    def Grades(self):
        self.hide()
        self.window_grade = GradesWindow(self)
        self.window_grade.show()


app = QApplication([])
win = First_Window()
win.show()
app.exec_()