import os
import sys
import sqlite3

from tkinter import *
from tkinter import ttk

from src.database import database
from src.user_functios import *

# database
db = database

# main
root = Tk()
root.title("Приложение")
icon = PhotoImage(file="img/logo.png")
root.iconphoto(False, icon)
root.geometry("1000x680")

canvas = Canvas(root, bg = 'white')
canvas.pack()

main_menu = Menu()
edit_menu = Menu() 

frame_title = ttk.Frame()
frame_title.pack(anchor=NW)

frame_menu = ttk.Frame(borderwidth=1, relief=SOLID)
frame_menu.pack(anchor=NW)

# frame title
img_title = PhotoImage(frame_title, file='img/logo.png')


# menu root
img_user = PhotoImage(file='img/user.png').subsample(3, 3)
btn_user = ttk.Button(frame_menu, image=img_user, command=open_autouser)
btn_user.pack(side="left")

img_private = PhotoImage(file='img/private.png').subsample(3, 3)
btn_private = ttk.Button(frame_menu, image=img_private)
btn_private.pack(side="left")

img_root = PhotoImage(file='img/root.png').subsample(3, 3)
btn_root = ttk.Button(frame_menu, image=img_root)
btn_root.pack(side="left")

img_web = PhotoImage(file='img/web.png').subsample(3, 3)
btn_web = ttk.Button(frame_menu, image=img_web)
btn_web.pack(side="left")

img_plug_in = PhotoImage(file='img/plug_in.png').subsample(4, 4)
btn_plug_in = ttk.Button(frame_menu, image=img_plug_in)
btn_plug_in.pack(side="left")

img_folder = PhotoImage(file='img/folder.png').subsample(4, 4)
btn_folder = ttk.Button(frame_menu, image=img_folder)
btn_folder.pack(side="left")

img_settings = PhotoImage(file='img/settings.png').subsample(4, 4)
btn_settings = ttk.Button(frame_menu, image=img_settings)
btn_settings.pack(side="left")



# table 
# data_adress = cur.execute("SELECT * FROM adress_table")
colums = ("title", "IP_adress", "port")

table_adress = ttk.Treeview(columns=colums, show="headings")
table_adress.pack(fill=BOTH, expand=1)

table_adress.heading("title", text='Наименование')
table_adress.heading("IP_adress", text='IP адрес')
table_adress.heading("port", text='Порт')

for row in cur.execute("SELECT * FROM adress_table"):
    table_adress.insert("", END, values=row)

text_version = Label(text="version 1.0")
text_version.pack(anchor=SE)

# main menu
file_menu = Menu(tearoff=0)
file_menu.add_command(label="New")
file_menu.add_command(label="Save")
file_menu.add_command(label="Open")
file_menu.add_separator()
file_menu.add_command(label="Exit")

edit_menu = Menu(tearoff=0)
edit_menu.add_cascade(label="Settings database")
edit_menu.add_cascade(label="Settings database")
edit_menu.add_cascade(label="Settings database")
edit_menu.add_cascade(label="Settings database")

main_menu.add_cascade(label="File", menu=file_menu)
main_menu.add_cascade(label="Edit", menu=edit_menu)
main_menu.add_cascade(label="View")

root.config(menu=main_menu)

root.mainloop()