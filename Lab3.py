# Program Name: Assignment3.py
# Course: IT3883/Section W01
# Student Name: Jessica Scales
# Assignment Number: Lab 3
# Due Date: 10/03/2025
# Purpose: This program creates a GUI application using Tkinter that allows
#          the user to type a Miles per Gallon (MPG) value and automatically
#          see the equivalent in Kilometers per Liter (KM/L).
#          The program updates as the user types and handles invalid input
#          (letters, blanks) without crashing.
# Resources: Python documentation, and Tkinter tutorials

import tkinter as tk   # Import tkinter for GUI

# Conversion constant: 1 MPG = 0.425143707 KM/L
CONVERSION_FACTOR = 0.425143707

# Function to perform conversion when user types
def convert_mpg_to_kmpl(event):
    try:
        # Get user input from the entry box
        mpg_value = float(entry.get())

        # Perform conversion
        kmpl_value = mpg_value * CONVERSION_FACTOR

        # Update result label (round to 3 decimals for readability)
        result_label.config(text=f"{kmpl_value:.3f} km/l")
    except:
        # If input is invalid (letters, empty, etc.), clear result
        result_label.config(text="")

# Create the main window
root = tk.Tk()
root.title("MPG to KM/L Converter")

# Create and place a label
label = tk.Label(root, text="Enter MPG:")
label.pack(pady=5)

# Create and place an entry box for input
entry = tk.Entry(root)
entry.pack(pady=5)

# Bind the entry box to the key release event so result updates automatically
entry.bind("<KeyRelease>", convert_mpg_to_kmpl)

# Create and place a label for the result
result_label = tk.Label(root, text="")  # Starts blank
result_label.pack(pady=10)

# Run the application
root.mainloop()
