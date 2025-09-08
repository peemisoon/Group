import tkinter as tk

# ฟังก์ชันสำหรับคำนวณ
def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())  # ใช้ eval สำหรับคำนวณ
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# สร้างหน้าต่างหลักของแอพ
root = tk.Tk()
root.title("เครื่องคิดเลข")

# สร้างช่องแสดงผล
entry = tk.Entry(root, width=20, font=("Arial", 24), borderwidth=2, relief="solid", justify="right")
entry.grid(row=0, column=0, columnspan=4)

# สร้างปุ่ม
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

# สร้างปุ่มใน UI
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=calculate).grid(row=row, column=col)
    else:
        tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=lambda text=text: button_click(text)).grid(row=row, column=col)

# ปุ่มล้างหน้าจอ
tk.Button(root, text="C", width=5, height=2, font=("Arial", 18), command=clear).grid(row=5, column=0, columnspan=4)

# เริ่มต้นแอพ
root.mainloop()

