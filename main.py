import os
import sys
import sqlite3

from tkinter import *
from tkinter import ttk

from src.database import database
from src.functios import *

# database
db = database


# main
root = Tk()
root.title("Приложение")
icon = PhotoImage(file="img/logo.png")
root.iconphoto(False, icon)
root.geometry("1000x680")

main_menu = Menu()

# menu root
img_user = PhotoImage(file='img/user.png').subsample(3, 3)
btn_user = ttk.Button(image=img_user, command=open_autouser)
btn_user.pack(anchor=NW)
btn_user.pack()

img_private = PhotoImage(file='img/private.png').subsample(3, 3)
btn_private = ttk.Button(image=img_private)
btn_private.pack(anchor=NW)
btn_private.pack()

img_root = PhotoImage(file='img/root.png').subsample(3, 3)
btn_root = ttk.Button(image=img_root)
btn_root.pack(anchor=NW)
btn_root.pack()

img_plug_in = PhotoImage(file='img/plug_in.png').subsample(4, 4)
btn_plug_in = ttk.Button(image=img_plug_in)
btn_plug_in.pack(anchor=NW)
btn_plug_in.pack()

text_version = Label(text="version 1.0")
text_version.pack(anchor=SE)

# main menu
file_menu = Menu(tearoff=0)
file_menu.add_command(label="New")
file_menu.add_command(label="Save")
file_menu.add_command(label="Open")
file_menu.add_separator()
file_menu.add_command(label="Exit")

main_menu.add_cascade(label="File", menu=file_menu)
main_menu.add_cascade(label="Edit")
main_menu.add_cascade(label="View")

root.config(menu=main_menu)

root.mainloop()