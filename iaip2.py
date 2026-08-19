#task 2 - online banking system with GUI
import tkinter as tk
from tkinter import messagebox

accounts = {}

current_user = None


def create_account():
    username = entry_username.get()
    password = entry_password.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "please fill both fields")
        return

    if username in accounts:
        messagebox.showerror("Error", "account already exists, try login")
        return

    accounts[username] = {"password": password, "balance": 0, "history": []}
    messagebox.showinfo("Success", "account created! now you can login")
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)


def login():
    global current_user

    username = entry_username.get()
    password = entry_password.get()

    if username not in accounts:
        messagebox.showerror("Error", "no account found with this username")
        return

    if accounts[username]["password"] != password:
        messagebox.showerror("Error", "wrong password")
        return

    current_user = username
    messagebox.showinfo("Success", "logged in as " + username)
    open_dashboard()


def open_dashboard():
    #hide login screen and show dashboard screen
    login_frame.pack_forget()
    dashboard_frame.pack()
    update_balance_label()
    label_welcome.config(text="welcome " + current_user + "!")


def deposit():
    amount = entry_amount.get()

    if amount == "":
        messagebox.showerror("Error", "enter an amount")
        return

    #check if its a number
    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "invalid input, enter a number")
        return

    if amount <= 0:
        messagebox.showerror("Error", "amount must be positive")
        return

    accounts[current_user]["balance"] += amount
    accounts[current_user]["history"].append("deposited: " + str(amount))
    update_balance_label()
    entry_amount.delete(0, tk.END)
    messagebox.showinfo("Success", "deposited " + str(amount))


def withdraw():
    amount = entry_amount.get()

    if amount == "":
        messagebox.showerror("Error", "enter an amount")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "invalid input, enter a number")
        return

    if amount <= 0:
        messagebox.showerror("Error", "amount must be positive")
        return

    if amount > accounts[current_user]["balance"]:
        messagebox.showerror("Error", "insufficient funds!")
        return

    accounts[current_user]["balance"] -= amount
    accounts[current_user]["history"].append("withdrew: " + str(amount))
    update_balance_label()
    entry_amount.delete(0, tk.END)
    messagebox.showinfo("Success", "withdrew " + str(amount))


def update_balance_label():
    bal = accounts[current_user]["balance"]
    label_balance.config(text="Balance: ₹" + str(bal))


def show_history():
    history = accounts[current_user]["history"]

    if len(history) == 0:
        messagebox.showinfo("Transaction History", "no transactions yet")
        return

    history_text = ""
    for item in history:
        history_text = history_text + item + "\n"

    messagebox.showinfo("Transaction History", history_text)


def logout():
    global current_user
    current_user = None
    dashboard_frame.pack_forget()
    login_frame.pack()
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)


#main window setup
window = tk.Tk()
window.title("Online Banking System")
window.geometry("400x400")

#---------- login/create account screen ----------
login_frame = tk.Frame(window)
login_frame.pack(pady=20)

tk.Label(login_frame, text="Online Banking System", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(login_frame, text="Username:").pack()
entry_username = tk.Entry(login_frame)
entry_username.pack()

tk.Label(login_frame, text="Password:").pack()
entry_password = tk.Entry(login_frame, show="*")
entry_password.pack()

tk.Button(login_frame, text="Login", command=login, width=20).pack(pady=5)
tk.Button(login_frame, text="Create Account", command=create_account, width=20).pack(pady=5)

#---------- dashboard screen (hidden at first) ----------
dashboard_frame = tk.Frame(window)

label_welcome = tk.Label(dashboard_frame, text="", font=("Arial", 14, "bold"))
label_welcome.pack(pady=10)

label_balance = tk.Label(dashboard_frame, text="Balance: ₹0", font=("Arial", 12))
label_balance.pack(pady=5)

tk.Label(dashboard_frame, text="Amount:").pack()
entry_amount = tk.Entry(dashboard_frame)
entry_amount.pack()

tk.Button(dashboard_frame, text="Deposit", command=deposit, width=20).pack(pady=5)
tk.Button(dashboard_frame, text="Withdraw", command=withdraw, width=20).pack(pady=5)
tk.Button(dashboard_frame, text="Transaction History", command=show_history, width=20).pack(pady=5)
tk.Button(dashboard_frame, text="Logout", command=logout, width=20).pack(pady=20)

window.mainloop()