from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random
import os

import sys
from database import log_question, init_db

init_db()
user_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
username = sys.argv[2] if len(sys.argv) > 2 else "Student"

root = None
text_var = None
output_box = None
gen_canvas = None
back_canvas = None

os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

mod_c_texts = [
    "The Pedestrian - Ray Bradbury",
    "Report on the Shadow Industry - Peter Carey",
    "Home - Catherine Cole",
    "Crouch End - Stephen King",
    "Dreamers - Melissa Lucashenko",
    "Dear Mrs Dunkley - Helen Garner",
    "The Sporting Spirit - George Orwell",
    "A Comparison - Sylvia Plath",
    "What He Said There - Sarah Vowell",
    "First Speech to the House - Linda Burney",
    "How to Live Before You Die - Steve Jobs",
    "Funeral Service of The Unknown Australian Soldier - Paul Keating",
    "The Fringe Benefits of Failure - JK Rowling",
    "Popcorn - Carol Chan",
    "Stopping By Woods on a Snowy Evening - Robert Frost",
    "An Absolutely Ordinary Rainbow - Les Murray",
    "The Surfer - Judith Wright",
    "May Your Pen Grace the Page - Luka Lesson",
]

# Question banks by type
imaginative_questions = [
    "Compose an imaginative piece inspired by {text} that explores the idea of belonging. In your response, explain how your study of the craft of writing has enabled you to create an engaging piece.",
    "Compose an imaginative piece inspired by {text} that explores the theme of memory. Then explain how your language choices reflect your study of the craft of writing.",
    "Compose an imaginative piece inspired by {text} that explores the idea of change. Then explain how your study of the craft of writing enabled you to engage your audience.",
    "Compose an imaginative piece inspired by {text} that explores the theme of loss. Then explain how your stylistic choices reflect the craft of writing.",
    "Compose an imaginative piece inspired by {text} that explores the idea of freedom. Then explain how your study of the craft of writing shaped your composition.",
    "Compose an imaginative piece inspired by {text} exploring the theme of resilience. Then explain how your composition reflects the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of hope. Then explain how your study of the craft of writing enabled you to engage your audience.",
    "Compose an imaginative piece inspired by {text} exploring the theme of justice. Then explain how your composition reflects your study of the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of identity and belonging. Then explain how your stylistic choices reflect the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of family. Then explain how your study of the craft of writing shaped your composition.",
    "Compose an imaginative piece inspired by {text} exploring the theme of conflict and resolution. Then explain how your stylistic choices reflect the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of change and transformation. Then explain how your composition reflects your study of the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of community. Then explain how your study of the craft of writing shaped your composition.",
    "Compose an imaginative piece inspired by {text} exploring the theme of sacrifice. Then explain how your composition reflects the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of friendship and connection. Then explain how your stylistic choices reflect your study of the craft of writing.",
    "Compose an imaginative piece inspired by {text} exploring the theme of courage. Then explain how your composition reflects your study of the craft of writing.",
]

discursive_questions = [
    "Compose a discursive piece inspired by {text} that explores the idea of identity. Then explain how your stylistic choices reflect your study of the craft of writing.",
    "Compose a discursive piece inspired by {text} that explores the relationship between the individual and society. Then reflect on your stylistic choices.",
    "Compose a discursive piece inspired by {text} that explores the idea of truth. Then reflect on how your language choices demonstrate the craft of writing.",
    "Compose a discursive piece inspired by {text} exploring the relationship between language and power. Then reflect on your stylistic choices.",
    "Compose a discursive piece inspired by {text} exploring the role of storytelling in society. Then reflect on your language choices.",
    "Compose a discursive piece inspired by {text} exploring the relationship between art and society. Then reflect on your language choices.",
    "Compose a discursive piece inspired by {text} exploring the relationship between language and identity. Then reflect on your language choices and how they demonstrate the craft of writing.",
    "Compose a discursive piece inspired by {text} exploring the idea of truth and its relationship to storytelling. Then reflect on your language choices.",
]

persuasive_questions = [
    "Compose a persuasive piece inspired by {text} that argues a position on a significant issue. Then reflect on how your study of the craft of writing shaped your composition.",
    "Compose a persuasive piece inspired by {text} arguing the importance of creativity in society. Then reflect on how your stylistic choices engage your audience.",
    "Compose a persuasive piece inspired by {text} arguing for the value of education. Then reflect on how your stylistic choices demonstrate the craft of writing.",
    "Compose a persuasive piece inspired by {text} arguing for the importance of cultural diversity. Then reflect on how your composition demonstrates the craft of writing.",
    "Compose a persuasive piece inspired by {text} arguing for the importance of empathy. Then reflect on how your language choices demonstrate the craft of writing.",
    "Compose a persuasive piece inspired by {text} arguing for the value of imagination in human experience. Then reflect on how your stylistic choices engage your audience.",
    "Compose a persuasive piece inspired by {text} arguing for the importance of storytelling. Then reflect on how your composition demonstrates the craft of writing.",
    "Compose a persuasive piece inspired by {text} arguing for a significant social change. Then reflect on how your composition demonstrates the craft of writing.",
]

analysis_questions = [
    "How does {text} use language creatively to evoke emotion and shape a perspective? In your response, make close reference to your prescribed text.",
    "Evaluate how the composer of {text} uses distinctive language features to convey ideas with power and precision. In your response, make close reference to your prescribed text.",
    "How does {text} demonstrate the power of language to describe the world and share a vision? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses voice, tone and imagery to create an engaging and distinctive piece of writing. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to evoke emotion and position the responder? In your response, make close reference to your prescribed text.",
    "How does {text} use figurative language to describe the world and shape the responder's perspective? In your response, make close reference to your prescribed text.",
    "How does {text} demonstrate the craft of writing through its use of imagery, tone and structure? In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use rhetoric to persuade and position the responder? In your response, make close reference to your prescribed text.",
    "How does {text} use language to evoke a particular emotional response in the responder? In your response, make close reference to your prescribed text.",
    "How does {text} demonstrate the craft of writing through its use of voice and narrative perspective? In your response, make close reference to your prescribed text.",
]

# Marks options: (display label, creative marks, reflection marks, total minutes)
MARKS_OPTIONS = [
    ("12 marks creative + 8 marks reflection (40 min)", 12, 8, 40),
    ("15 marks creative + 5 marks reflection (40 min)", 15, 5, 40),
    ("10 marks creative + 10 marks reflection (40 min)", 10, 10, 40),
    ("20 marks imaginative/creative (40 min)", 20, 0, 40),
]

last_question = [None]
timer_job = [None]
timer_seconds = [0]

def stop_timer():
    if timer_job[0]:
        root.after_cancel(timer_job[0])
        timer_job[0] = None

def start_timer(seconds):
    stop_timer()
    timer_seconds[0] = seconds
    tick()

def tick():
    s = timer_seconds[0]
    mins = s // 60
    secs = s % 60
    time_str = f"{mins:02d}:{secs:02d}"
    if s <= 0:
        timer_label.config(text="⏰ Time's up!", fg="#f44336")
        return
    elif s <= 60:
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#f44336")
    elif s <= 180:
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#FFA726")
    else:
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#FFAB91")
    timer_seconds[0] -= 1
    timer_job[0] = root.after(1000, tick)

def generate_question():
    text = text_var.get()
    marks_index = MARKS_OPTIONS[[m[0] for m in MARKS_OPTIONS].index(marks_var.get())]
    label, creative, reflection, minutes = marks_index

    # Pick question type based on selection
    if creative == 20:
        pool = imaginative_questions
    elif creative >= 15:
        pool = discursive_questions + imaginative_questions
    else:
        pool = imaginative_questions + discursive_questions + persuasive_questions

    while True:
        q = random.choice(pool).format(text=text)
        if q != last_question[0]:
            last_question[0] = q
            break

    output_box.config(state=NORMAL)
    output_box.delete("1.0", END)
    output_box.insert(END, q)
    output_box.config(state=DISABLED)

    if reflection > 0:
        info_label.config(text=f"📝 {creative} marks creative + {reflection} marks reflection  |  ⏳ {minutes} minutes")
    else:
        info_label.config(text=f"📝 {creative} marks imaginative/creative  |  ⏳ {minutes} minutes")

    start_timer(minutes * 60)

def go_back():
    root.destroy()
    os.system(f"python welcome.py {user_id} \"{username}\"")

# WINDOW
root = Tk()
root.title("Module C - The Craft of Writing")
root.geometry("1280x900")
root.configure(bg="#1a0800")

# BACKGROUND
bg_canvas = Canvas(root, width=1280, height=900,
                   bg="#1a0800", highlightthickness=0)
bg_canvas.place(x=0, y=0)

particles = []
for i in range(100):
    x = random.randint(0, 1280)
    y = random.randint(0, 900)
    size = random.randint(1, 4)
    speed = random.uniform(0.3, 1.5)
    color = random.choice([
        "#FF5722", "#FFAB91", "#ffffff",
        "#BF360C", "#FF8A65", "#ffcc02"
    ])
    particles.append([x, y, size, speed, color])

stars = []
for i in range(6):
    x = random.randint(0, 1280)
    y = random.randint(0, 400)
    speed = random.uniform(8, 20)
    length = random.randint(60, 150)
    stars.append([x, y, speed, length])

def animate_background():
    bg_canvas.delete("particles")
    bg_canvas.delete("stars")
    for p in particles:
        x, y, size, speed, color = p
        bg_canvas.create_oval(x, y, x+size, y+size,
                              fill=color, outline="",
                              tags="particles")
        p[1] -= speed
        if p[1] < 0:
            p[0] = random.randint(0, 1280)
            p[1] = 900
    for s in stars:
        x, y, speed, length = s
        bg_canvas.create_line(x, y, x+length, y+20,
                              fill="#FFAB91", width=2,
                              tags="stars")
        bg_canvas.create_line(x, y, x+length//2, y+10,
                              fill="white", width=1,
                              tags="stars")
        s[0] += speed
        s[1] += speed * 0.3
        if s[0] > 1400:
            s[0] = random.randint(-200, 0)
            s[1] = random.randint(0, 400)
            s[2] = random.uniform(8, 20)
            s[3] = random.randint(60, 150)
    root.after(30, animate_background)

animate_background()

# SCROLLABLE CANVAS
main_canvas = Canvas(root, bg="#1a0800", highlightthickness=0)
main_canvas.place(x=0, y=0, relwidth=1, relheight=1)

scrollbar = Scrollbar(root, orient=VERTICAL, command=main_canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)
main_canvas.configure(yscrollcommand=scrollbar.set)

frame = Frame(main_canvas, bg="#1a0800")
frame_window = main_canvas.create_window((0, 0), window=frame, anchor="nw")

def on_frame_configure(e):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))

def on_canvas_configure(e):
    main_canvas.itemconfig(frame_window, width=e.width)

frame.bind("<Configure>", on_frame_configure)
main_canvas.bind("<Configure>", on_canvas_configure)

def on_mousewheel(e):
    main_canvas.yview_scroll(int(-1*(e.delta/120)), "units")

main_canvas.bind_all("<MouseWheel>", on_mousewheel)

# STYLE
style = ttk.Style()
style.theme_use("clam")
style.configure("Glow.TCombobox",
                fieldbackground="#BF360C",
                background="#BF360C",
                foreground="white",
                bordercolor="#FF5722",
                lightcolor="#FF5722",
                darkcolor="#FF5722",
                borderwidth=3,
                relief="flat",
                padding=10,
                font=("Arial", 13))
style.map("Glow.TCombobox",
          fieldbackground=[("readonly", "#BF360C")],
          foreground=[("readonly", "white")],
          bordercolor=[("focus", "#FFAB91"),
                       ("hover", "#FFAB91")])

# HERO IMAGE
try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 280))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="Module C",
          font=("Arial", 30, "bold"),
          bg="#FF5722", fg="white",
          width=60, pady=40).pack()

# TOP BANNER
Frame(frame, bg="#BF360C", height=5).pack(fill=X)

# MODULE BADGE
badge_frame = Frame(frame, bg="#1a0800")
badge_frame.pack(pady=(20, 0))
Label(badge_frame, text="◆ MODULE C ◆",
      font=("Arial", 13, "bold"),
      bg="#BF360C", fg="white",
      padx=20, pady=5).pack()

# TITLE
title_label = Label(frame,
                    text="The Craft of Writing",
                    font=("Arial", 30, "bold"),
                    bg="#1a0800", fg="white")
title_label.pack(pady=15)

glow_colors = ["#ffffff", "#FFAB91", "#FF5722",
               "#FFAB91", "#ffffff"]
glow_index = [0]

def pulse_title():
    color = glow_colors[glow_index[0] % len(glow_colors)]
    title_label.config(fg=color)
    glow_index[0] += 1
    root.after(400, pulse_title)

pulse_title()

Label(frame,
      text="Generate unique Band 6 questions aligned to the NESA Module C rubric",
      font=("Arial", 12),
      bg="#1a0800", fg="#FFAB91").pack(pady=5)

# DIVIDER
divider = Canvas(frame, width=700, height=3,
                 bg="#1a0800", highlightthickness=0)
divider.pack(pady=15)
divider.create_line(0, 1, 700, 1, fill="#FF5722", width=2)
divider.create_line(250, 1, 450, 1, fill="#FFAB91", width=3)

# INFO CARDS
cards_frame = Frame(frame, bg="#1a0800")
cards_frame.pack(pady=10)

card_data = [
    ("✍️", "Compose", "Write imaginative,\ndiscursive or persuasive"),
    ("🎨", "Craft", "Use language with\npower and precision"),
    ("💡", "Reflect", "Explain your\nstylistic choices"),
]

for icon, title, desc in card_data:
    card = Frame(cards_frame, bg="#2d1000",
                 relief="flat", padx=20, pady=15)
    card.pack(side=LEFT, padx=15)
    Label(card, text=icon, font=("Arial", 24),
          bg="#2d1000", fg="white").pack()
    Label(card, text=title, font=("Arial", 12, "bold"),
          bg="#2d1000", fg="#FFAB91").pack()
    Label(card, text=desc, font=("Arial", 10),
          bg="#2d1000", fg="#a0a0b0",
          justify=CENTER).pack()

# DIVIDER 2
divider2 = Canvas(frame, width=700, height=3,
                  bg="#1a0800", highlightthickness=0)
divider2.pack(pady=15)
divider2.create_line(0, 1, 700, 1, fill="#FF5722", width=2)

# TEXT DROPDOWN
Label(frame, text="Select Your Prescribed Text:",
      font=("Arial", 13, "bold"),
      bg="#1a0800", fg="white").pack(pady=(10, 8))

text_var = StringVar(value=mod_c_texts[0])
text_dropdown = ttk.Combobox(frame, textvariable=text_var,
                              values=mod_c_texts,
                              font=("Arial", 13),
                              width=45,
                              state="readonly",
                              style="Glow.TCombobox")
text_dropdown.pack(ipady=10)

# MARKS DROPDOWN
Label(frame, text="Select Question Type:",
      font=("Arial", 13, "bold"),
      bg="#1a0800", fg="white").pack(pady=(15, 8))

marks_var = StringVar(value=MARKS_OPTIONS[0][0])
marks_dropdown = ttk.Combobox(frame, textvariable=marks_var,
                               values=[m[0] for m in MARKS_OPTIONS],
                               font=("Arial", 12),
                               width=50,
                               state="readonly",
                               style="Glow.TCombobox")
marks_dropdown.pack(ipady=8)

# INFO LABEL
info_label = Label(frame, text="Select a question type and generate to start the timer",
                   font=("Arial", 12), bg="#1a0800", fg="#FFA726")
info_label.pack(pady=(15, 0))

# TIMER LABEL
timer_label = Label(frame, text="",
                    font=("Arial", 22, "bold"),
                    bg="#1a0800", fg="#FFAB91")
timer_label.pack(pady=5)

# GENERATE BUTTON
BTN_WIDTH = 500
BTN_HEIGHT = 65
pulse_size = [0]
pulse_growing = [True]

def draw_gen(color, outline):
    gen_canvas.delete("all")
    gen_canvas.create_rectangle(0, 0, BTN_WIDTH+2, BTN_HEIGHT+2,
                                fill="#1a0800",
                                outline="#BF360C", width=6)
    gen_canvas.create_rectangle(3, 3, BTN_WIDTH-1, BTN_HEIGHT-1,
                                fill=color,
                                outline=outline, width=3)
    gen_canvas.create_text(BTN_WIDTH//2, BTN_HEIGHT//2,
                           text="✦ Generate Question ✦",
                           fill="white",
                           font=("Arial", 15, "bold"))

def pulse_button():
    outline_colors = ["#FF5722", "#FFAB91", "#ffffff",
                      "#FFAB91", "#FF5722"]
    if pulse_growing[0]:
        pulse_size[0] += 1
        if pulse_size[0] >= 4:
            pulse_growing[0] = False
    else:
        pulse_size[0] -= 1
        if pulse_size[0] <= 0:
            pulse_growing[0] = True
    color = outline_colors[pulse_size[0] % len(outline_colors)]
    draw_gen("#BF360C", color)
    root.after(100, pulse_button)

def on_enter_gen(e):
    draw_gen("#E64A19", "#ffffff")

def on_leave_gen(e):
    draw_gen("#BF360C", "#FF5722")

def on_click_gen(e):
    generate_question()

Label(frame, bg="#1a0800").pack(pady=10)

gen_canvas = Canvas(frame, width=BTN_WIDTH, height=BTN_HEIGHT,
                    bg="#1a0800", highlightthickness=0,
                    cursor="hand2")
gen_canvas.pack(pady=15)
draw_gen("#BF360C", "#FF5722")
pulse_button()
gen_canvas.bind("<Enter>", on_enter_gen)
gen_canvas.bind("<Leave>", on_leave_gen)
gen_canvas.bind("<Button-1>", on_click_gen)

# OUTPUT BOX
Label(frame, text="Your Question:",
      font=("Arial", 13, "bold"),
      bg="#1a0800", fg="#FFAB91").pack(pady=(20, 8))

output_box = Text(frame, height=6, width=72,
                  font=("Arial", 13),
                  bg="#2d1000", fg="white",
                  wrap=WORD, padx=20, pady=15,
                  relief="flat",
                  insertbackground="white",
                  state=DISABLED)
output_box.pack(pady=10)

# BOTTOM BUTTONS
btn_row = Frame(frame, bg="#1a0800")
btn_row.pack(pady=25)

# BACK BUTTON
back_canvas = Canvas(btn_row, width=220, height=50,
                     bg="#1a0800", highlightthickness=0,
                     cursor="hand2")
back_canvas.pack(side=LEFT, padx=20)

def draw_back(color):
    back_canvas.delete("all")
    back_canvas.create_rectangle(2, 2, 218, 48,
                                 fill=color,
                                 outline="#FF5722", width=2)
    back_canvas.create_text(110, 25,
                            text="← Back to Home",
                            fill="white",
                            font=("Arial", 12, "bold"))

def back_enter(e):
    draw_back("#3a1a00")

def back_leave(e):
    draw_back("#2d1000")

draw_back("#2d1000")
back_canvas.bind("<Enter>", back_enter)
back_canvas.bind("<Leave>", back_leave)
back_canvas.bind("<Button-1>", lambda e: go_back())

# CLEAR BUTTON
clear_canvas = Canvas(btn_row, width=220, height=50,
                      bg="#1a0800", highlightthickness=0,
                      cursor="hand2")
clear_canvas.pack(side=LEFT, padx=20)

def draw_clear(color):
    clear_canvas.delete("all")
    clear_canvas.create_rectangle(2, 2, 218, 48,
                                  fill=color,
                                  outline="#f44336", width=2)
    clear_canvas.create_text(110, 25,
                             text="✕ Clear Question",
                             fill="white",
                             font=("Arial", 12, "bold"))

def clear_enter(e):
    draw_clear("#4a1a1a")

def clear_leave(e):
    draw_clear("#2d1010")

def on_clear_click(e):
    output_box.config(state=NORMAL)
    output_box.delete("1.0", END)
    output_box.config(state=DISABLED)
    last_question[0] = None
    stop_timer()
    timer_label.config(text="")
    info_label.config(text="Select a question type and generate to start the timer")

draw_clear("#2d1010")
clear_canvas.bind("<Enter>", clear_enter)
clear_canvas.bind("<Leave>", clear_leave)
clear_canvas.bind("<Button-1>", on_clear_click)

Label(frame, bg="#1a0800", pady=20).pack()

root.mainloop()