
import tkinter as tk
from tkinter import messagebox, simpledialog
import time
from datetime import datetime
import threading
import winsound

# Data store chese list
# [time, work, question, answer, done]
reminders = []

# Alarm control
alarm_running = False


# Alarm sound play chese function
def play_alarm():
    while alarm_running:
        winsound.Beep(1000, 500)
        time.sleep(0.2)


# Alarm start chese function
def start_alarm():
    global alarm_running

    if not alarm_running:
        alarm_running = True

        alarm_thread = threading.Thread(
            target=play_alarm,
            daemon=True
        )

        alarm_thread.start()


# Alarm stop chese function
def stop_alarm():
    global alarm_running
    alarm_running = False


# 1. Reminder add chese function
def add_reminder():

    t = time_entry.get().strip()
    w = work_entry.get().strip()
    q = ques_entry.get().strip()
    a = ans_entry.get().strip()

    if t and w and q and a:

        # Time format check
        try:
            datetime.strptime(t, "%H:%M")

        except ValueError:

            messagebox.showwarning(
                "Warning",
                "Time ni HH:MM format lo enter cheyyi.\nExample: 21:35"
            )

            return

        reminders.append([t, w, q, a, False])

        messagebox.showinfo(
            "Success",
            "Reminder add ayindi! ✅"
        )

        time_entry.delete(0, tk.END)
        work_entry.delete(0, tk.END)
        ques_entry.delete(0, tk.END)
        ans_entry.delete(0, tk.END)

        update_list()

    else:

        messagebox.showwarning(
            "Warning",
            "Anni boxes fill cheyyi"
        )


# 2. Reminder list update chese function
def update_list():

    listbox.delete(0, tk.END)

    for i, r in enumerate(reminders):

        status = "✅" if r[4] else "⏰"

        listbox.insert(
            tk.END,
            f"{status} {r[0]} - {r[1]}"
        )


# 3. Time check chese function
def check_time():

    now = datetime.now().strftime("%H:%M")

    for i, r in enumerate(reminders):

        # Time match ayite alarm start
        if r[0] == now and r[4] is False:

            # Same minute lo malli popup rakunda
            r[4] = "asking"

            start_alarm()

            ask_quiz(i)

    # Prati 1 second ki time check
    root.after(1000, check_time)


# 4. Quiz popup function
def ask_quiz(index):

    r = reminders[index]

    while True:

        answer = simpledialog.askstring(

            "Time ayindi! ⏰",

            f"Pani: {r[1]}\n\n"
            f"Question: {r[2]}\n\n"
            f"Answer enter cheyyi:"
        )

        # Cancel click cheste
        if answer is None:

            messagebox.showwarning(
                "Answer kavali",
                "Correct answer iche varaku alarm agadu!"
            )

            continue

        # Correct answer
        if answer.strip().lower() == r[3].strip().lower():

            stop_alarm()

            reminders[index][4] = True

            messagebox.showinfo(
                "Shabash! 🎉",
                "Correct Answer!\nAlarm stopped 🔕"
            )

            # Score update
            current_score = int(
                score_label.cget("text").split(":")[1]
            )

            score_label.config(
                text=f"Score: {current_score + 1}"
            )

            update_list()

            break

        # Wrong answer
        else:

            messagebox.showwarning(
                "Try Again",
                "Wrong answer! Alarm continue avtundi 🔔"
            )


# 5. Main Window
root = tk.Tk()

root.title("Time + Gnanam App - Version 1")

root.geometry("400x500")


# App heading
tk.Label(

    root,

    text="Time + Gnanam App",

    font=("Arial", 16, "bold")

).pack(pady=10)


# Time input
tk.Label(

    root,

    text="Time - HH:MM format"

).pack()


time_entry = tk.Entry(root)

time_entry.pack()


# Work input
tk.Label(

    root,

    text="Pani - Example: Product stock check"

).pack()


work_entry = tk.Entry(root)

work_entry.pack()


# Question input
tk.Label(

    root,

    text="Question"

).pack()


ques_entry = tk.Entry(root)

ques_entry.pack()


# Answer input
tk.Label(

    root,

    text="Correct Answer"

).pack()


ans_entry = tk.Entry(root)

ans_entry.pack()


# Add reminder button
tk.Button(

    root,

    text="Add Reminder",

    command=add_reminder,

    bg="green",

    fg="white"

).pack(pady=10)


# Reminder list
listbox = tk.Listbox(

    root,

    width=50

)

listbox.pack(pady=10)


# Score
score_label = tk.Label(

    root,

    text="Score: 0",

    font=("Arial", 14)

)

score_label.pack()


# Time checking start
check_time()


# App run
root.mainloop()