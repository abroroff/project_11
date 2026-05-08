from PyQt5.QtWidgets import *
import json

class PointsWindow(QWidget):
    def __init__(self, obj):
        super().__init__()

        self.main_window = obj

        self.v_main = QVBoxLayout()
        self.h_point = QHBoxLayout()
        self.h_btn = QHBoxLayout()

        self.name_edi = QLineEdit()
        self.name_edi.setPlaceholderText("Enter name...")
        self.s_lbl = QLabel("Choose subject:")
        self.s_lbl.setStyleSheet("font-size:15px;")
        self.s_combo = QComboBox()
        self.s_combo.addItem("Programming")
        self.s_combo.addItem("Mathematics")
        self.s_combo.addItem("Religious")
        self.s_combo.addItem("Philosophy")
        self.s_combo.addItem("History")

        self.p_text = QLabel("Point:")
        self.p_text.setStyleSheet("font-size:15px;")
        self.p_lbl = QLabel()
        self.p_lbl.setStyleSheet("font-size:20px;")
        self.back_btn = QPushButton("Back")
        self.back_btn.clicked.connect(self.Back)
        self.ok_btn = QPushButton("Ok")
        self.ok_btn.clicked.connect(self.Ok)

        self.v_main.addWidget(self.name_edi)
        self.v_main.addWidget(self.s_lbl)
        self.v_main.addWidget(self.s_combo)
        self.h_point.addWidget(self.p_text)
        self.h_point.addWidget(self.p_lbl)
        self.h_btn.addWidget(self.back_btn,1)
        self.h_btn.addWidget(self.ok_btn,1)

        self.v_main.addLayout(self.h_point)
        self.v_main.addLayout(self.h_btn)

        self.setLayout(self.v_main)
    
    def Back(self):
        self.hide()
        self.main_window.show()

    def Ok(self):
        cnt = 0
        name = self.name_edi.text()
        subject = self.s_combo.currentText()
        with open("data.json", "r") as r:
            k = json.load(r)
        for i in k:
            i["point"] = int(i["point"])
            if i["name"] == name and i["subject"] == subject:
                self.p_lbl.setText(str(i["point"]))
                cnt += 1
        if cnt == 0:
            QMessageBox().warning(self, "Warning", "Invalid subject")
