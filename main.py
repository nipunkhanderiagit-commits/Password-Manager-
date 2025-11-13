from tkinter import *
from tkinter import messagebox
from random import randint,shuffle,choice
import pyperclip

from altair.vega import padding

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letter=[choice(letters) for char in range(randint(8, 10))]
    password_symbol=[choice(symbols) for char in range(randint(2, 4))]
    password_num=[choice(numbers) for char in range(randint(2, 4))]

    password_list= password_letter + password_symbol + password_num

    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website_val=website_entry.get()
    email_val=email_entry.get()
    password_val=password_entry.get()


    if len(website_val)>0 and len(password_val)>0:
        is_ok = messagebox.askokcancel("Confirm details", message=f"Are these correct?\n "
                                                              f"Website:{website_val} \n "
                                                              f"Email/Username: {email_val}\n "
                                                              f"Password: {password_val}")

        if is_ok:
            with open("data.txt","a") as file:
                file.write(f"{website_val} | {email_val} | {password_val}\n")
            website_entry.delete(0,END)
            password_entry.delete(0,END)
    else:
        messagebox.showinfo(title="Oops", message="You cannot leave the fields empty")



# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)

canvas=Canvas(height=200,width=200)
logo=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=logo)
canvas.grid(column=1,row=0)


website=Label(text="Website:")
website.grid(column=0,row=1)
email=Label(text="Email/Username:")
email.grid(column=0,row=2)
password=Label(text="Password:")
password.grid(column=0,row=3)

website_entry=Entry(width=35)
website_entry.grid(column=1,row=1,columnspan=2)
website_entry.focus()
email_entry=Entry(width=35)
email_entry.grid(column=1,row=2,columnspan=2)
email_entry.insert(0,"payalrawal8000@gmail.com")
password_entry=Entry(width=18)
password_entry.grid(column=1,row=3)

generate_password_button=Button(text="Generate Password",command=password_generator)
generate_password_button.grid(column=2,row=3)
add_button=Button(text="Add",width=36,command=save)
add_button.grid(column=1,row=4,columnspan=2)


window.mainloop()