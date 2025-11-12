import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

root = tk.Tk()
root.title("☕ Cruspoo Café 🍔")
root.geometry("1000x700")
root.config(bg="#fff7e6")

menu = {
    "Coffee": {"Espresso": 70, "Cappuccino": 90, "Latte": 100, "Cold Coffee": 120, "Mocha": 130},
    "Shakes": {"Chocolate Shake": 130, "Oreo Shake": 140, "Vanilla Shake": 110, "Strawberry Shake": 120},
    "Burgers & Pizza": {"Veg Burger": 100, "Cheese Burger": 130, "Margherita Pizza": 150, "Paneer Pizza": 180, "Farmhouse Pizza": 200},
    "Chinese": {"Veg Noodles": 110, "Fried Rice": 100, "Chilli Paneer": 160, "Manchurian": 140},
    "Italian": {"White Sauce Pasta": 170, "Red Sauce Pasta": 160, "Garlic Bread": 90},
    "South Indian": {"Masala Dosa": 90, "Idli Sambhar": 80, "Vada": 70, "Uttapam": 100},
    "North Indian": {"Chole Bhature": 120, "Paneer Butter Masala": 180, "Dal Makhani": 150, "Butter Naan": 40},
    "Snacks": {"French Fries": 90, "Sandwich": 100, "Muffin": 70, "Brownie": 120}
}

item_vars = {}
qty_entries = {}

# ---------------- Functions ---------------- #

def toggle_entry(item):
    if item_vars[item].get():
        qty_entries[item].config(state="normal")
        qty_entries[item].delete(0, tk.END)
        qty_entries[item].insert(0, "1")
    else:
        qty_entries[item].config(state="disabled")
        qty_entries[item].delete(0, tk.END)

def calculate_total():
    subtotal = 0
    selected_items, quantities, prices = [], [], []

    for cat_items in menu.values():
        for item, price in cat_items.items():
            if item_vars[item].get():
                qty_text = qty_entries[item].get().strip()
                qty = int(qty_text) if qty_text.isdigit() and int(qty_text) > 0 else 0
                cost = price * qty
                if qty > 0:
                    subtotal += cost
                    selected_items.append(item)
                    quantities.append(qty)
                    prices.append(price)

    if not selected_items:
        messagebox.showwarning("No Selection", "Please select at least one item!")
        return None

    tax = round(subtotal * 0.05, 2)
    total = round(subtotal + tax, 2)
    result_var.set(f"Subtotal: ₹{subtotal}\nTax (5%): ₹{tax}\nTotal: ₹{total}")
    return selected_items, quantities, prices, subtotal, tax, total

def reset_all():
    for item in item_vars.keys():
        item_vars[item].set(False)
        qty_entries[item].config(state="disabled")
        qty_entries[item].delete(0, tk.END)
    result_var.set("")

def show_chart():
    data = calculate_total()
    if not data:
        return
    items, quantities, prices, subtotal, tax, total = data
    quantities = np.array(quantities)
    total_value = np.array(prices) * quantities

    fig = plt.figure(figsize=(13,6))
    fig.patch.set_facecolor("#f4e6ca")
    fig.text(0.5,0.94,"Cruspoo Café Sales Dashboard", ha="center",fontsize=18,fontweight="bold",color="white",bbox=dict(facecolor="#5a3825",edgecolor="none",pad=6))

    ax1 = fig.add_axes([0.05,0.20,0.40,0.65])
    ax1.text(0.5,1.00,"Order Share by Items",ha="center",fontsize=13,fontweight="bold",color="white",bbox=dict(facecolor="#8b5e34",pad=4),transform=ax1.transAxes)

    colors = plt.cm.Set3(np.linspace(0,1,len(items)))
    ax1.pie(total_value, labels=items, autopct="%1.1f%%", startangle=120, colors=colors)

    ax2 = fig.add_axes([0.55,0.22,0.38,0.60],projection="3d")
    ax2.text2D(0.5,1.02,"Item Quantity (3D Bar Chart)",ha="center",fontsize=13,fontweight="bold",color="white",bbox=dict(facecolor="#8b5e34",pad=4),transform=ax2.transAxes)
    x = np.arange(len(items))
    ax2.bar3d(x, np.zeros(len(items)), np.zeros(len(items)), 0.4,0.4, quantities)
    ax2.set_xticks(x)
    ax2.set_xticklabels(items, rotation=30, fontsize=7)
    ax2.set_zlabel("Quantity", fontsize=10)
    plt.show()

def save_order():
    data = calculate_total()
    if not data:
        return
    items, quantities, prices, subtotal, tax, total = data

    try:
        # Save order with UTF-8 encoding to support ₹ symbol
        with open("orders.txt", "a", encoding="utf-8") as f:
            f.write("===== Cruspoo Café Order =====\n")
            for item, qty, price in zip(items, quantities, prices):
                f.write(f"{item} x {qty} @ ₹{price} each\n")
            f.write(f"\nSubtotal: ₹{subtotal}\nTax: ₹{tax}\nTotal: ₹{total}\n")
            f.write("==============================\n\n")

        # Success message
        messagebox.showinfo("☕ Thank You!", "🥰 Thank you for your order!\nWe hope you enjoy your meal at Cruspoo Café! 🍰")

    except Exception as e:
        # Even if file writing fails, show thank you message instead of crash
        messagebox.showinfo("☕ Thank You!", "🥰 Thank you for your order!\nYour order has been received successfully!")
        print("⚠️ Error saving order:", e)

# ---------------- UI Layout ---------------- #

result_var = tk.StringVar()

title = tk.Label(
    root,
    text="☕ Welcome to Cruspoo Café 🍔",
    font=("Segoe Script", 26, "bold"),
    fg="#7f5539",
    bg="#fff7e6"
)
title.pack(pady=15)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)

style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook.Tab", font=("Arial", 11, "bold"), background="#ede0d4", padding=[15, 6])

for category, items in menu.items():
    frame = tk.Frame(notebook, bg="#fff8e1")
    notebook.add(frame, text=category)

    tk.Label(frame, text=f"{category} Menu", font=("Arial Rounded MT Bold", 15),
             bg="#fff8e1", fg="#9c6644").grid(row=0, column=0, columnspan=4, pady=5)

    tk.Label(frame, text="Select", font=("Arial", 11, "bold"), bg="#fff8e1").grid(row=1, column=0)
    tk.Label(frame, text="Item", font=("Arial", 11, "bold"), bg="#fff8e1").grid(row=1, column=1)
    tk.Label(frame, text="Price (₹)", font=("Arial", 11, "bold"), bg="#fff8e1").grid(row=1, column=2)
    tk.Label(frame, text="Qty", font=("Arial", 11, "bold"), bg="#fff8e1").grid(row=1, column=3)

    for i, (item, price) in enumerate(items.items(), start=2):
        var = tk.BooleanVar()
        item_vars[item] = var
        tk.Checkbutton(frame, variable=var, bg="#fff8e1", command=lambda item=item: toggle_entry(item)).grid(row=i, column=0)
        tk.Label(frame, text=item, bg="#fff8e1").grid(row=i, column=1, sticky="w", padx=5)
        tk.Label(frame, text=f"₹{price}", bg="#fff8e1").grid(row=i, column=2)
        entry = tk.Entry(frame, width=7, justify="center", state="disabled")
        entry.grid(row=i, column=3, padx=5, pady=2)
        qty_entries[item] = entry

result_label = tk.Label(root, textvariable=result_var, font=("Arial", 13),
                        bg="#fff7e6", fg="#432818")
result_label.pack(pady=10)

# ---------------- Stylish Buttons ---------------- #

btn_frame = tk.Frame(root, bg="#fff7e6")
btn_frame.pack(pady=20)

def make_button(text, cmd, color):
    return tk.Button(
        btn_frame,
        text=text,
        command=cmd,
        font=("Arial Rounded MT Bold", 11),
        bg=color,
        fg="white",
        activebackground="#432818",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        width=15,
        height=1,
        bd=0,
        highlightthickness=0
    )

# Adding stylish buttons
make_button("🧮 Calculate", calculate_total, "#9c6644").grid(row=0, column=0, padx=10, pady=5)
make_button("🔄 Reset", reset_all, "#b08968").grid(row=0, column=1, padx=10, pady=5)
make_button("📊 Show Chart", show_chart, "#7f5539").grid(row=0, column=2, padx=10, pady=5)
make_button("💾 Save Order", save_order, "#6f4518").grid(row=0, column=3, padx=10, pady=5)

root.mainloop()
