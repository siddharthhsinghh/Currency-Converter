import tkinter as tk
from tkinter import ttk, messagebox
import requests

# Fetch currency rates
def get_rates(base_currency):
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        response = requests.get(url)
        data = response.json()
        return data["rates"]
    except:
        messagebox.showerror("Error", "Unable to fetch exchange rates!")
        return None

def convert():
    amount = amount_entry.get()
    from_curr = from_currency.get()
    to_curr = to_currency.get()

    if not amount:
        messagebox.showwarning("Input Error", "Enter an amount")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showwarning("Input Error", "Amount must be a number")
        return

    rates = get_rates(from_curr)

    if rates and to_curr in rates:
        converted = amount * rates[to_curr]
        result_label.config(text=f"{amount} {from_curr} = {converted:.2f} {to_curr}")
    else:
        messagebox.showerror("Error", "Conversion failed!")


# ---------------- GUI -----------------
root = tk.Tk()
root.title("Real-Time Currency Converter")
root.geometry("400x300")
root.resizable(False, False)

title = tk.Label(root, text="Currency Converter", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Dropdown currency list
currency_list = ["USD", "INR", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY"]

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Amount:").grid(row=0, column=0, padx=5, pady=5)
amount_entry = tk.Entry(frame, width=15)
amount_entry.grid(row=0, column=1)

tk.Label(frame, text="From:").grid(row=1, column=0, padx=5)
from_currency = ttk.Combobox(frame, values=currency_list, width=12, state="readonly")
from_currency.grid(row=1, column=1)
from_currency.set("USD")

tk.Label(frame, text="To:").grid(row=2, column=0, padx=5)
to_currency = ttk.Combobox(frame, values=currency_list, width=12, state="readonly")
to_currency.grid(row=2, column=1)
to_currency.set("INR")

convert_btn = tk.Button(root, text="Convert", command=convert, font=("Arial", 12), width=12, bg="#4CAF50", fg="white")
convert_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=10)

root.mainloop()
