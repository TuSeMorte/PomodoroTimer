import math
import tkinter as tk
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 30
CHECK='✓'
reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    timer_label.config(fg=GREEN, text="Timer")
    checkmark_label.config(text="")
    canvas.itemconfig(timer_text, text='00:00')
    window.after_cancel(timer)
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1
    work_secs=WORK_MIN*60
    short_break_secs=SHORT_BREAK_MIN*60
    long_break_secs=LONG_BREAK_MIN*60
    if reps % 2 != 0:
        count_down(work_secs)
        timer_label.config(fg=GREEN, text="Work")
    elif reps % 8 == 0:
        count_down(long_break_secs)
        timer_label.config(fg=RED, text="Break")
    else:
        count_down(short_break_secs)
        timer_label.config(fg=PINK, text="break")

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global timer
    minutes = math.floor(count / 60)
    seconds = count % 60
    canvas.itemconfig(timer_text, text=f"{minutes:02d}:{seconds:02d}")
    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        if reps % 2 == 0:
            checkmark_label.config(text=CHECK * (reps // 2))
# ---------------------------- UI SETUP ------------------------------- #

window = tk.Tk()
window.title('Pomodoro')
window.config(padx=100, pady=50, bg=YELLOW)

timer_label = tk.Label(text="Timer", font=(FONT_NAME,40,"bold"))
timer_label.config(fg=GREEN, bg=YELLOW)
timer_label.grid(row=0, column=1)

#canvas
canvas = tk.Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_image = tk.PhotoImage(file='tomato.png')
canvas.create_image(100, 112, image=tomato_image)
timer_text = canvas.create_text(100, 130, text='00:00', font=(FONT_NAME, 35, "bold"), fill="white")
canvas.grid(row=1, column=1)


# buttons
start_button = tk.Button(text="Start", font=(FONT_NAME,15,"bold"), command=start_timer)
start_button.config(fg="black", highlightbackground=YELLOW)
start_button.grid(row=2, column=0)

stop_button = tk.Button(text="Reset", font=(FONT_NAME,15,"bold"), command=reset_timer)
stop_button.config(fg="black", highlightbackground=YELLOW)
stop_button.grid(row=2, column=2)

#Check marks

checkmark_label = tk.Label(font=(FONT_NAME,25,"bold"))
checkmark_label.config(fg=GREEN, bg=YELLOW)
checkmark_label.grid(row=3, column=1)

window.mainloop()

