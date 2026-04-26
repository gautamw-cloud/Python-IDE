import tkinter as tk
from tkinter import filedialog
import subprocess

#Run Code
def run_code():
    code = text_box.get("1.0", tk.END)

    with open("temp.py", "w") as file:
        file.write(code)

    result = subprocess.run(["python", "temp.py"], capture_output=True, text=True)

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result.stdout + result.stderr)

# Open File 
def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("Python Files", "*.py")])
    
    if file_path:
        with open(file_path, "r") as file:
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, file.read())

#Save File 
def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".py")
    
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_box.get("1.0", tk.END))

#Clear Output
def clear_output():
    output_box.delete("1.0", tk.END)

#UI
root = tk.Tk()
root.title("Simple IDE")

text_box = tk.Text(root, height=15, width=60)
text_box.pack()

# Buttons
tk.Button(root, text="Open", command=open_file).pack()
tk.Button(root, text="Save", command=save_file).pack()
tk.Button(root, text="Run Code", command=run_code).pack()
tk.Button(root, text="Clear Output", command=clear_output).pack()

output_box = tk.Text(root, height=10, width=60, bg="black", fg="white")
output_box.pack()

root.mainloop()