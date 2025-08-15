import tkinter as tk

# Button click function
def click(button_text):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + button_text)

# Clear the entry
def clear():
    entry.delete(0, tk.END)

# Evaluate the expression
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry box
entry = tk.Entry(root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill=tk.BOTH, padx=10, pady=10)

# Buttons frame
buttons_frame = tk.Frame(root)
buttons_frame.pack()

# Button layout
buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+")
]

for row in buttons:
    frame_row = tk.Frame(buttons_frame)
    frame_row.pack(expand=True, fill="both")
    for btn_text in row:
        if btn_text == "=":
            btn = tk.Button(frame_row, text=btn_text, font=("Arial", 14), command=calculate)
        else:
            btn = tk.Button(frame_row, text=btn_text, font=("Arial", 14), command=lambda t=btn_text: click(t))
        btn.pack(side="left", expand=True, fill="both")

# Clear button
clear_btn = tk.Button(root, text="Clear", font=("Arial", 14), bg="red", fg="white", command=clear)
clear_btn.pack(fill="both", padx=10, pady=10)

root.mainloop()
