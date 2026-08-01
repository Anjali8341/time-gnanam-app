
import tkinter as tk
from tkinter import messagebox
import time
from datetime import datetime

# App data store chese list - idi React lo useState laga
reminders = [] # [time, work, question, answer, done]

# 1. Reminder add chese function
def add_reminder():
    t = time_entry.get()
    w = work_entry.get()
    q = ques_entry.get()
    a = ans_entry.get()

    if t and w and q and a:
        reminders.append([t, w, q, a, False])
        messagebox.showinfo("Success", "Reminder add ayindi! ✅")
        time_entry.delete(0, tk.END)
        work_entry.delete(0, tk.END)
        ques_entry.delete(0, tk.END)
        ans_entry.delete(0, tk.END)
        update_list()
    else:
        messagebox.showwarning("Warning", " anni boxes fill cheyyi")

# 2. List update chese function
def update_list():
    listbox.delete(0, tk.END)
    for i, r in enumerate(reminders):
        status = "✅" if r[4] else "⏰"
        listbox.insert(tk.END, f"{status} {r[0]} - {r[1]}")

# 3. Time check chese function - prati 10 sec ki run avtundi
def check_time():
    now = datetime.now().strftime("%H:%M")
    for i, r in enumerate(reminders):
        if r[0] == now and r[4] == False:
            ask_quiz(i)
    root.after(10000, check_time) # 10 sec tarvata malli check chey

# 4. Quiz popup function
def ask_quiz(index):
    r = reminders[index]
    answer = simpledialog.askstring("Time ayindi! ⏰", f"Pani: {r[1]}\n\nQuestion: {r[2]}")

    if answer:
        if answer.lower() == r[3].lower():
            messagebox.showinfo("Shabash! 🎉", "Correct! Nuvvu genius")
            score_label.config(text=f"Score: {int(score_label.cget('text').split(':')[1]) + 1}")
        else:
            messagebox.showinfo("Try Again", f"Wrong. Correct Answer: {r[3]}")

    reminders[index][4] = True # done ani mark chey
    update_list()

# 5. Main Window
root = tk.Tk()
root.title("Time + Gnanam App - Version 1")
root.geometry("400x500")

tk.Label(root, text="Time + Gnanam App", font=("Arial", 16, "bold")).pack(pady=10)

# Input fields
tk.Label(root, text="Time - HH:MM format").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Pani - Example: 4000 product stock check").pack()
work_entry = tk.Entry(root)
work_entry.pack()

tk.Label(root, text="Telugu Question").pack()
ques_entry = tk.Entry(root)
ques_entry.pack()

tk.Label(root, text="Answer").pack()
ans_entry = tk.Entry(root)
ans_entry.pack()

tk.Button(root, text="Add Reminder", command=add_reminder, bg="green", fg="white").pack(pady=10)

# List of reminders
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

# Score
score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
score_label.pack()

# Extra import for popup
from tkinter import simpledialog

# Time checking start
check_time()

root.mainloop()