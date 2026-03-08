from tkinter import *
import random
import string

def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for i in range(12))
    
    password_entry.delete(0, END)
    password_entry.insert(0, password)

root = Tk()
root.title("Random Password Generator")
root.geometry("350x200")

title_label = Label(root, text="Random Password Generator", font=("Arial", 14))
title_label.pack(pady=10)

password_entry = Entry(root, width=30, font=("Arial", 12))
password_entry.pack(pady=10)

generate_button = Button(root, text="GENERATE", command=generate_password)
generate_button.pack(pady=10)

root.mainloop()