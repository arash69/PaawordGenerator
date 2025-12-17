import main
import tkinter as tk
from tkinter import messagebox


#Creating the main window
root = tk.Tk()
#Setting a title for the window
root.title("Password Generator")
#Making all elements of the window
#Lable for the header of the window
lbl_header = tk.Label(root, text="Password Generator")
lbl_header.grid(row=0, column=0, columnspan=4)
#Label for password length
lbl_length = tk.Label(root, text="Length: ")
lbl_length.grid(row=1, column=0)
#Entry for password length entry
ent_length = tk.Entry(root)
ent_length.grid(row=1, column=1)
ent_length.insert(0, "15")
#Label for number of capitals
lbl_caps = tk.Label(root, text="Capitals: ")
lbl_caps.grid(row=1, column=2)
#Entry for the number of capitals
ent_caps = tk.Entry(root)
ent_caps.grid(row=1, column=3)
ent_caps.insert(0, "1")
#Label for special characters
lbl_spls = tk.Label(root, text="Specials")
lbl_spls.grid(row=2, column=0)
#Entry for special characters
ent_spls = tk.Entry(root)
ent_spls.grid(row=2, column=1)
ent_spls.insert(0, "1")
#Label for number characters
lbl_nums = tk.Label(root, text="Numbers")
lbl_nums.grid(row=2, column=2)
#Entry for number of number characters
ent_nums = tk.Entry(root)
ent_nums.grid(row=2, column=3)
ent_nums.insert(0, "1")
#Label for showing the generated password
lbl_pass = tk.Label(root, text="Click the left button first!")
lbl_pass.grid(row=3, column=2, columnspan=2)

# length = int(ent_length.get() or '15')
# capitals = int(ent_caps.get() or '1')
# specials = int(ent_spls.get() or '1')
# numbers = int(ent_nums.get() or '1')

def generate_pass():
    try:
        length = int(ent_length.get())
        caps = int(ent_caps.get())
        spls = int(ent_spls.get())
        nums = int(ent_nums.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")
    password = main.pass_gen(length, caps, spls, nums)
    #password = main.pass_gen(int(ent_length.get() or '15'), int(ent_caps.get() or '1'), int(ent_spls.get() or '1'), int(ent_nums.get() or '1'))
    lbl_pass.config(text=password)


#Button for generating password
btn_genPass = tk.Button(root, text="Generate Password", command=generate_pass)
btn_genPass.grid(row=3, column=0, columnspan=2)

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(lbl_pass["text"])
    messagebox.showinfo("Info", "Password Copied!")

#Button for copying the generated password
btn_copy = tk.Button(root, text="Copy Password", command=copy_to_clipboard)
btn_copy.grid(row=4, column=0, columnspan=4)

root.mainloop()

