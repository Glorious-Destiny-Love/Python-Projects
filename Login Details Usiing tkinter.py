import tkinter as tk

#Windows Settings 
root = tk.Tk()
root.title("Login Page")
root.geometry("600x450")
root.resizable(False, False)
root.configure(bg="#14213D")


#Declaring string variables
name_var = tk.StringVar()
passw_var = tk.StringVar()

#Functiomm to display login page
def show_welcome():
    login_frame.destroy()

    welcome_frame = tk.Frame(root, bg="white", padx=50, pady=40)

    welcome_frame.place(relx=0.5, rely=0.5, anchor="center")

    #Welcome Heading
    welcome_label = tk.Label(welcome_frame, text="WELCOME!", font=("Arial", 25, "bold"), bg="white", fg="#14213D")
    welcome_label.pack(pady=15)

    #Display Username
    user_label = tk.Label(welcome_frame, text=f"Hello, {name_var.get()}!", font=("Arial", 16), bg="white", fg="#0077B6")
    user_label.pack(pady=10)

    #Welcome Message
    message = tk.Label(welcome_frame, text="You have succcesfully logged in.", font=("Arial", 11), bg="white", fg="gray")
    message.pack(pady=10)

    #LogOut Function
    logout_btn = tk.Button(
        welcome_frame, 
        text="LOGOUT", 
        command=logout, 
        font=("Arial", 11, "bold"),
        bg="#0077B6",
        fg="white",
        width=15,
        bd=0,
        pady=8,
        cursor="hand2"
    )
    logout_btn.pack(pady=20)

#Defining a function that will get the name and the password and print them on the screen
def submit():
    name = name_var.get()
    password = passw_var.get()

    if name == "" or password == "":
        message_label.config(text="Please fill in all fields!", fg="red")
    else:
        show_welcome()
    

#Function to create login page
def create_login_page():
    global login_frame, message_label

#Creating the login frame
    login_frame = tk.Frame(
        root,
        bg="white",
        padx=40,
        pady=30
    )
    login_frame.place(relx=0.5, rely=0.5, anchor="center")

#Heading
    heading = tk.Label(
        login_frame,
        text="WELCOME BACK",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#14213D"
    )
    heading.grid(row=0, column=0, columnspan=2, pady=10)

#Subheading
    subheading = tk.Label(
        login_frame,
        text="Please login to comtinue",
        font=("Arial", 10),
        bg="white",
        fg="gray"
    )
    subheading.grid(row=1, column=0, columnspan=2, pady=5)

#Username Label
    name_label  = tk.Label(login_frame, text="Username", font=("Arial", 11, "bold"), bg="white", fg="#14213D")
    name_label.grid(row=2, column=0, sticky="w", pady=10)

#Username Entry
    name_entry = tk.Entry(login_frame, textvariable=name_var, font=("Arial", 12), width=12, bd=2, relief="groove")
    name_entry.grid(row=3, column=0, columnspan=2, pady=5, sticky="ew")

#Password Label
    passw_label = tk.Label(login_frame, text="Password", font=("Arial", 11, "bold"), bg="white", fg="#14213D")
    passw_label.grid(row=4, column=0, sticky="w", pady=10)

#Password Entry
    passw_entry = tk.Entry(login_frame, textvariable=passw_var, font=("Arial", 12), width=25, show="*")
    passw_entry.grid(row=5, column=0, columnspan=2, pady=5, sticky="ew")

#Function to show or hide password
    def toggle_password():

        
        if show_password.get():
            passw_entry.config(show="")
        else:
            passw_entry.config(show="*")

#Show Password Checkbox
    show_password = tk.BooleanVar(value=False)

    show_password_check = tk.Checkbutton(
        login_frame,
        text="Show Password",
        variable=show_password,
        command=toggle_password,
        bg="white",
        fg="#14213D",
        font=("Arial", 9),
        activebackground="white",
        cursor="hand2"
    )

    show_password_check.grid(row=6, column=0, columnspan=2, sticky="w", pady=5)

#Login Button
    sub_btn = tk.Button(
        login_frame,
        text="LOGIN",
        command=submit,
        font=("Arial", 11, "bold"),
        bg="#0077B6",
        fg="white",
        activebackground="#023E8A",
        activeforeground="white",
        width=20,
        bd=0,
        pady=8,
        cursor="hand2"
    )
    sub_btn.grid(row=7, column=0, columnspan=2, pady=20)

#Message Label
    message_label = tk.Label(login_frame, text="", font=("Arial", 9), bg="white")
    message_label.grid(row=8, column=0, columnspan=2)

#Create login page
create_login_page()


root.mainloop()