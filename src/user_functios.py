import os
from tkinter import *
from tkinter import ttk
from src.database import database

# database
cur = database

# open window for authorization users
def open_autouser():
    user_auto = Tk()
    user_auto.title("Авторизация")
    # icon = PhotoImage(file="...\img\logo.png")
    # user_auto.iconphoto(False, icon)
    user_auto.geometry("700x120")

    text_user = Label(user_auto, text="User:")
    text_user.pack()

    entry_user = ttk.Entry(user_auto)
    entry_user.pack()

    text_pass = Label(user_auto, text="Password:")
    text_pass.pack()

    entry_pass = ttk.Entry(user_auto)
    entry_pass.pack()

    btn_auto = Button(user_auto, text="Войти", font=14, command=authorization_user)
    btn_auto.pack()

# authorization
def authorization_user():
    pass