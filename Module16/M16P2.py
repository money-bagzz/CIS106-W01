import tkinter as tk
from tkinter import ttk, messagebox

total_extended_price = 0.0

# Computes extended price by returning
# the product of quantity * price
# ------------------------------------
def compute_extended(quantity, price):
    ep = quantity * price
    if ep > 100000:
        return ep * 0.1
    return ep


# Retrieves the quantity and price entries and passes them
# through the compute_extended function to calculate variable "extended_price", 
# then updates the total_extended_price variable accordingly. 
# Afterwards, the function inserts the results into the UI table, and updates 
# the total displayed on the screen. Additionally, a file is created which
# stores all data relating to the calculation, indicating each new entry with
# a line break.
# -------------
def calculate():
    global total_extended_price
    
    try:
        quantity = int(quantity_entry.get())
        price = float(price_entry.get())
        
        if quantity < 0 or price < 0:
            messagebox.showerror("Input Error!", "Please enter valid integers.")
            return
        
        extended_price = compute_extended(quantity, price)
        total_extended_price += extended_price
        
        results.insert("", "end", values = (
            quantity,
            f"${price:,.2f}",
            f"${extended_price:,.2f}"
        ))
        
        total_label.config(
            text = f"Total Extended Price: ${total_extended_price:,.2f}"    
        )
        
        with open("extended_price_results.txt", "a") as file:
            file.write(
                f"Quantity: {quantity}\n"
                f"Price: ${price:,.2f}\n"
                f"Extended Price: ${extended_price:,.2f}\n"
                "---------------------------------------\n"
            )
    except ValueError:
        messagebox.showerror("Input Error!", "Please enter valid integers.")


# Resets/Deletes all previous recorded price entries
# by iterating through the results table and deleting its items.
def reset():
    global total_extended_price
    total_extended_price = 0.0
    
    for item in results.get_children():
        results.delete(item)
        
    total_label.config(text = "Total Extended Price: $0.00")
    
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


# Title Text
# ----------
root = tk.Tk()
root.title("Extended Price Calculator")
root.geometry("600x450")

title_label = tk.Label(
    root,
    text = "Extended Price Calculator",
    font = ("Arial", 18, "bold")
)
title_label.pack(pady = 15)

input_frame = tk.Frame(root)
input_frame.pack(pady = 10)


# Quantity Entry
# --------------
tk.Label(input_frame, text = "Quantity:").grid(
    row = 0, column = 0, padx = 10, pady = 5    
)

quantity_entry = tk.Entry(input_frame)
quantity_entry.grid(row = 0, column = 1, padx = 10, pady = 5)


# Price Entry
# -----------
tk.Label(input_frame, text = "Price:").grid(
    row = 1, column = 0, padx = 10, pady = 5    
)

price_entry = tk.Entry(input_frame)
price_entry.grid(row = 1, column = 1, padx = 10, pady = 5)


# Calculate Button
# ----------------
button_frame = tk.Frame(root)
button_frame.pack(pady = 10)

tk.Button(
    button_frame,
    text = "Calculate",
    command = calculate    
).grid(row = 0, column = 0, padx = 10)


# Reset Button
# ------------
tk.Button(
    button_frame,
    text = "Reset",
    command = reset    
).grid(row = 0, column = 1, padx = 10)

# Results Table
# -------------
columns = ("Quantity", "Price", "Extended Price")
results = ttk.Treeview(
    root,
    columns = columns,
    show = "headings",
    height = 8    
)

for column in columns:
    results.heading(column, text = column)
    results.column(column, anchor = "center", width = 170)
results.pack(pady = 15, padx = 20, fill = "x")

# Total
# -----
total_label = tk.Label(
    root,
    text = "Total Extended Price: $0.00",
    font = ("Arial", 14, "bold")    
)
total_label.pack(pady = 10)

# Startup
# -------
root.mainloop()
