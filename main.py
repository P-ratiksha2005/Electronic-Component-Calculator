
import tkinter as tk
from tkinter import ttk, messagebox
import math

def calculate():
    try:
        choice = calculation.get()

        if choice == "Ohm's Law":
            voltage = float(value1.get())
            resistance = float(value2.get())

            if resistance == 0:
                raise ValueError("Resistance cannot be zero")

            result = voltage / resistance
            output.config(text=f"Current = {result:.4f} Ampere")

        elif choice == "Capacitor Charge":
            capacitance = float(value1.get())
            voltage = float(value2.get())

            if capacitance < 0:
                raise ValueError("Capacitance cannot be negative")

            charge = capacitance * voltage
            output.config(text=f"Charge = {charge:.4f} Coulomb")

        elif choice == "Inductive Reactance":
            frequency = float(value1.get())
            inductance = float(value2.get())

            if frequency < 0 or inductance < 0:
                raise ValueError("Values cannot be negative")

            reactance = 2 * math.pi * frequency * inductance
            output.config(text=f"Reactance = {reactance:.4f} Ohm")

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))

def update_labels(event=None):
    choice = calculation.get()

    if choice == "Ohm's Law":
        label1.config(text="Voltage (V)")
        label2.config(text="Resistance (Ohm)")

    elif choice == "Capacitor Charge":
        label1.config(text="Capacitance (Farad)")
        label2.config(text="Voltage (V)")

    elif choice == "Inductive Reactance":
        label1.config(text="Frequency (Hz)")
        label2.config(text="Inductance (Henry)")

    output.config(text="Result will appear here")

root = tk.Tk()
root.title("Electronic Component Calculator")
root.geometry("500x480")
root.configure(bg="#17202A")
root.resizable(False, False)

title = tk.Label(
    root,
    text="ELECTRONIC COMPONENT CALCULATOR",
    font=("Arial", 17, "bold"),
    bg="#17202A",
    fg="#F1C40F"
)
title.pack(pady=25)

calculation = ttk.Combobox(
    root,
    values=[
        "Ohm's Law",
        "Capacitor Charge",
        "Inductive Reactance"
    ],
    state="readonly",
    width=28
)
calculation.pack(pady=10)
calculation.set("Ohm's Law")
calculation.bind("<<ComboboxSelected>>", update_labels)

label1 = tk.Label(
    root, text="Voltage (V)",
    bg="#17202A", fg="white",
    font=("Arial", 12)
)
label1.pack(pady=8)

value1 = tk.Entry(root, font=("Arial", 12), width=25)
value1.pack()

label2 = tk.Label(
    root, text="Resistance (Ohm)",
    bg="#17202A", fg="white",
    font=("Arial", 12)
)
label2.pack(pady=8)

value2 = tk.Entry(root, font=("Arial", 12), width=25)
value2.pack()

button = tk.Button(
    root,
    text="CALCULATE",
    command=calculate,
    bg="#F1C40F",
    fg="black",
    font=("Arial", 12, "bold"),
    padx=25,
    pady=8
)
button.pack(pady=25)

output = tk.Label(
    root,
    text="Result will appear here",
    bg="#17202A",
    fg="#2ECC71",
    font=("Arial", 14, "bold")
)
output.pack(pady=10)

root.mainloop()
