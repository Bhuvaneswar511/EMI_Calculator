import tkinter as tk
from tkinter import ttk

def calculate_emi():
    """Calculates EMI based on principal, rate, and time."""
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get()) / 1200  # Monthly interest rate
        time = int(time_entry.get())

        emi = (principal * rate * (1 + rate)**time) / ((1 + rate)**time - 1)
        total_payment = emi * time
        total_interest = total_payment - principal

        emi_label.config(text=f"EMI: ₹{emi:.2f}")
        total_payment_label.config(text=f"Total Payment: ₹{total_payment:.2f}")
        total_interest_label.config(text=f"Total Interest: ₹{total_interest:.2f}")

    except ValueError:
        emi_label.config(text="Invalid input")
        total_payment_label.config(text="")
        total_interest_label.config(text="")

# Create the main window
root = tk.Tk()
root.title("EMI Calculator")

# Labels and Entry fields
principal_label = ttk.Label(root, text="Principal Amount (₹):")
principal_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
principal_entry = ttk.Entry(root)
principal_entry.grid(row=0, column=1, padx=10, pady=5)

rate_label = ttk.Label(root, text="Annual Interest Rate (%):")
rate_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
rate_entry = ttk.Entry(root)
rate_entry.grid(row=1, column=1, padx=10, pady=5)

time_label = ttk.Label(root, text="Loan Tenure (Months):")
time_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
time_entry = ttk.Entry(root)
time_entry.grid(row=2, column=1, padx=10, pady=5)

calculate_button = ttk.Button(root, text="Calculate", command=calculate_emi)
calculate_button.grid(row=3, column=0, columnspan=2, pady=10)

# Result labels
emi_label = ttk.Label(root, text="")
emi_label.grid(row=4, column=0, columnspan=2, pady=5)

total_payment_label = ttk.Label(root, text="")
total_payment_label.grid(row=5, column=0, columnspan=2, pady=5)

total_interest_label = ttk.Label(root, text="")
total_interest_label.grid(row=6, column=0, columnspan=2, pady=5)

root.mainloop()