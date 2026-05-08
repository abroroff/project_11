from PyQt5.QtWidgets import *
import json

class GradesWindow(QWidget):
    def __init__(self, obj):
        super().__init__()

        self.main_window = obj

        self.v_main = QVBoxLayout()
        self.h_lbl = QHBoxLayout()
        self.h_ls = QHBoxLayout()
        self.h_btn = QHBoxLayout()

        self.name_edi = QLineEdit()
        self.name_edi.setPlaceholderText("Enter name...")
        self.sub_lbl = QLabel("Subjects      ")
        self.grade_lbl = QLabel("              Grades")
        self.list_l = QListWidget()
        self.back_btn = QPushButton("Back")
        self.back_btn.clicked.connect(self.Back)
        self.ok_btn = QPushButton("Ok")
        self.ok_btn.clicked.connect(self.Ok)

        self.v_main.addWidget(self.name_edi)
        self.h_lbl.addWidget(self.sub_lbl)
        self.h_lbl.addWidget(self.grade_lbl)
        self.h_ls.addWidget(self.list_l)
        self.h_btn.addWidget(self.back_btn)
        self.h_btn.addWidget(self.ok_btn)

        self.v_main.addLayout(self.h_lbl)
        self.v_main.addLayout(self.h_ls)
        self.v_main.addLayout(self.h_btn)

        self.setLayout(self.v_main)
    
    def Back(self):
        self.hide()
        self.main_window.show()

    def Ok(self):
        cnt = 0
        name = self.name_edi.text()
        with open("data.json", "r") as r:
            k = json.load(r)
        for i in k:
            i["point"] = int(i["point"])
            if i["name"] == name:
                self.list_l.addItem(f'''{i["subject"]} \t\t {2 if i["point"] < 60 else
                                    3 if 60 <= i["point"] < 75 else 4 if 75 <= i["point"] <= 90 else 5}''')
                cnt += 1
                self.name_edi.clear()
        if cnt == 0:
            QMessageBox().warning(self, "Warning", "Invalid name")