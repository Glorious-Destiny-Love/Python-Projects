import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt6.QtCore import Qt
from datetime import datetime

#Creating the window
app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("My Login Page")
window.setGeometry(100, 100, 600, 450)
window.setStyleSheet("background-color: #14213D;")

#Creating the dashboard window
dashboard = QWidget()
dashboard.setWindowTitle("Welcome Dashboard")
dashboard.setGeometry(150, 150, 600, 450)
dashboard.setStyleSheet("background-color: #14213D")

#Creating the dashboard layout
dashboard_layout = QVBoxLayout()

#Welcome Heading
welcome_label = QLabel("WELCOME DANIEL!")
welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
welcome_label.setStyleSheet("""
    color: white;
    font-size: 28px;
    font-weight: bold;
""")
dashboard_layout.addWidget(welcome_label)

#Profile Section
profile_label = QLabel("")
profile_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
profile_label.setStyleSheet("""
    color: white:
    font-size: 16px;
    padding: 15px;
""")
dashboard_layout.addWidget(profile_label)

#Date and Time Label
time_label = QLabel("")
time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
time_label.setStyleSheet("""
    color: white;
    font-size: 16px;
    padding: 10px
""")
dashboard_layout.addWidget(time_label)



#Display the Date and Time
current_time = datetime.now()
time_label.setText(current_time.strftime("%d-%m-%Y %I:%M %p"))

#Function for Logout Button
def logout():
    dashboard.hide()
    window.show()

#Logout Button
logout_button = QPushButton("LOGOUT")
logout_button.setStyleSheet("""
    backgrounnd-color: #0077B6;
    color: white;
    padding: 12px;
    border-radius: 8px;
    font-size: 15px;
    font-weight: bold;
""")
dashboard_layout.addWidget(logout_button)
logout_button.clicked.connect(logout)

dashboard.setLayout(dashboard_layout)



#Creating the Windows layout
layout = QVBoxLayout()
layout.setContentsMargins(100, 40, 100, 40)
layout.setSpacing(15)


#Heading 
heading = QLabel("WELCOME BACK")
heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
heading.setStyleSheet("""
    color: white;
    font-size: 28px;
    font-weight: bold;
""")
layout.addWidget(heading)

#Username
username = QLineEdit()
username.setPlaceholderText("Enter Username")
username.setStyleSheet("""
    QLineEdit {
    backgrounnd-color: white;
    color: black;
    padding: 12px;
    border-radius: 6px;
    font-size: 14px;
    }
""")
layout.addWidget(username)

#Function for login Button
def login():
    name = username.text()
    user_password = password.text()

    if name == "" or user_password == "":
        message.setText("Please fill in all fields")
    else:
        welcome_label.setText(f"WELCOME, {name}!")

        profile_label.setText(f"Username: {name}\nAccount Status: Active")
        dashboard.show()
        window.hide()
    

#Function For Show Password
def toggle_password():
    if password.echoMode() == QLineEdit.EchoMode.Password:
        password.setEchoMode(QLineEdit.EchoMode.Normal)

        show_password.setText("Hide Password")
    else:
        password.setEchoMode(QLineEdit.EchoMode.Password)
        show_password.setText("Show Password")

#Function to Clear Passowrd and Username
def clear_fields():
    reply = QMessageBox.question(
        window, 
        "Confirm Clear", 
        "Are you sure you want to clear all fields?",
        QMessageBox.StandardButton.Yes |
        QMessageBox.StandardButton.No
    )

    if reply == QMessageBox.StandardButton.Yes:
        username.clear()
        password.clear()
        message.setText("")

   
#Password
password =  QLineEdit()
password.setPlaceholderText("Enter Password")
password.setEchoMode(QLineEdit.EchoMode.Password)

password.setStyleSheet("""
    QLineEdit{
    backgorund-color: white;
    color: black;
    padding: 12px;
    border-radius: 6px;
    font-size: 14px;
    }
""")
layout.addWidget(password)

#Show passwords button
show_password = QPushButton("Show Password")
layout.addWidget(show_password)
show_password.clicked.connect(toggle_password)

#Clear Password and username button
clear_button = QPushButton("CLEAR")
layout.addWidget(clear_button)
clear_button.clicked.connect(clear_fields)

#Login Button
login_button = QPushButton("LOGIN")
login_button.setStyleSheet("""
    QPushButton{
    backgorund-color: #0077B6;
    color: white;
    padding: 12px;
    border-radius: 6px;
    font-size: 15px;
    font-weight: bold;
    }
    QPushButton:hover{
    backgrouund-color: #023E8A;
    }
""")
layout.addWidget(login_button)
login_button.clicked.connect(login)

#Message Label
message = QLabel("")
message.setAlignment(Qt.AlignmentFlag.AlignCenter)
message.setStyleSheet("""
    color: white;
    font-size: 13px;
""")
layout.addWidget(message)

#Displaying the winndow
window.setLayout(layout)
window.show()
sys.exit(app.exec())