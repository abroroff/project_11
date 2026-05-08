from PyQt5.QtWidgets import *
import json

class AddWindow(QWidget):
    def __init__(self, obj):
        super().__init__()

        self.main_window = obj

        self.v_main = QVBoxLayout()
        self.h_subject = QHBoxLayout()
        self.h_point = QHBoxLayout()
        self.h_btn = QHBoxLayout()

        self.name = QLineEdit()
        self.name.setPlaceholderText("Student name...")
        self.s_lbl = QLabel("Subject:")

        self.s_combo = QComboBox()
        self.s_combo.addItem("Programming")
        self.s_combo.addItem("Mathematics")
        self.s_combo.addItem("Religious")
        self.s_combo.addItem("Philosophy")
        self.s_combo.addItem("History")

        self.p_lbl = QLabel("Add point:")
        self.point = QLineEdit()
        self.back_btn = QPushButton("Back")
        self.back_btn.clicked.connect(self.Back)
        self.ok_btn = QPushButton("Ok")
        self.ok_btn.clicked.connect(self.Ok)

        self.v_main.addWidget(self.name)
        self.h_subject.addWidget(self.s_lbl)
        self.h_subject.addWidget(self.s_combo,1)
        self.h_point.addWidget(self.p_lbl)
        self.h_point.addWidget(self.point)
        self.h_btn.addWidget(self.back_btn)
        self.h_btn.addWidget(self.ok_btn)


        self.v_main.addLayout(self.h_subject)
        self.v_main.addLayout(self.h_point)
        self.v_main.addLayout(self.h_btn)

        self.setLayout(self.v_main)

    def Back(self):
        self.hide()
        self.main_window.show()
    
    def Ok(self):
        name = self.name.text()
        subject = self.s_combo.currentText()
        point = self.point.text()
        dc = {"name":name, "subject":subject, "point":point}

        if name and subject and point:
            try:
                with open("data.json", "r") as r:
                    k = json.load(r)
            except(FileNotFoundError, json.JSONDecodeError):
                k = []
            for i in k:
                if i["name"] == name and i["subject"] == subject:
                    QMessageBox().warning(self, "Warning", "This student has been added")
                    return
            k.append(dc)
            with open("data.json", "w") as w:
                json.dump(k, w, indent=4)  
            QMessageBox().information(self, "Good", "Added successful")
            self.name.clear()
            self.point.clear()
        else:
            QMessageBox().warning(self, "Warning", "Fill blank fully")