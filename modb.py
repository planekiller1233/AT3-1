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

mod_b_texts = [
    "Feed - MT Anderson",
    "The Curious Incident of the Dog in the Night-time - Mark Haddon",
    "Coast Road - Robert Gray",
    "Oodgeroo Noonuccal Poetry",
    "Namatjira - Scott Rankin",
    "A Midsummer Night's Dream - William Shakespeare",
    "Stasiland - Anna Funder",
    "The Truman Show - Peter Weir",
    "Frank Hurley: The Man Who Made History - Simon Nasht",
]

all_questions = [
    "Evaluate how the distinctive qualities of {text} contribute to its overall meaning. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} construct meaning through the interplay of form, language and ideas? In your response, make close reference to your prescribed text.",
    "Assess the effectiveness of {text} in conveying its key themes to the responder. In your response, make close reference to your prescribed text.",
    "To what extent does your personal interpretation of {text} align with its central ideas? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses its distinctive language features to establish its unique qualities. In your response, make close reference to your prescribed text.",
    "How does {text} explore complex ideas through its distinctive use of form and structure? In your response, make close reference to your prescribed text.",
    "Evaluate the ways in which {text} challenges the responder to develop a personal response. In your response, make close reference to your prescribed text.",
    "Analyse how the composer of {text} uses language to create a distinctive representation of ideas. In your response, make close reference to your prescribed text.",
    "How does {text} use characterisation to explore its central ideas and themes? In your response, make close reference to your prescribed text.",
    "To what extent does {text} establish its distinctive qualities through its use of language and form? In your response, make close reference to your prescribed text.",
    "Analyse how {text} invites the responder to develop an informed personal interpretation of its meaning. In your response, make close reference to your prescribed text.",
    "How does the structure of {text} contribute to its exploration of complex ideas and themes? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses its distinctive textual features to shape the responder's understanding. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the relationship between ideas, form and language to create meaning. In your response, make close reference to your prescribed text.",
    "How does {text} use imagery to establish its distinctive qualities and convey its central ideas? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their personal interpretation of its themes? In your response, make close reference to your prescribed text.",
    "Analyse how the composer of {text} uses narrative voice to shape the responder's understanding of its ideas. In your response, make close reference to your prescribed text.",
    "How does {text} represent the significance of its central ideas through its distinctive use of language? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} establishes its distinctive qualities through its use of structural and language features. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses symbolism to convey its central ideas and establish its distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} explore complex ideas in ways that invite a personal and informed response? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use its distinctive form to shape the responder's understanding of its themes? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses tone to establish its distinctive qualities and convey complex ideas. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language features to create a unique and distinctive textual experience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents complex ideas through its distinctive use of characterisation and language. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses its structural features to explore its central ideas and establish its distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} challenge the responder to develop an informed personal interpretation of its meaning and significance? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use its distinctive language features to shape the responder's personal response? In your response, make close reference to your prescribed text.",
    "Analyse how the composer of {text} uses juxtaposition to explore complex ideas and establish distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} explore the relationship between its form and its central ideas to create meaning? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses its distinctive textual features to invite a personal and informed response from the responder. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses dialogue to reveal its central ideas and establish its distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} represent the significance of its themes through its distinctive use of form and language? In your response, make close reference to your prescribed text.",
    "To what extent does {text} establish its distinctive qualities through the interplay of ideas, language and form? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses motif to shape the responder's understanding of its central ideas. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use allusion to deepen the responder's understanding of its themes and ideas? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the complexity of its central ideas through its distinctive use of language and structure. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores its central ideas in ways that establish its significance as a literary text. In your response, make close reference to your prescribed text.",
    "How does {text} use setting to establish its distinctive qualities and convey its central ideas? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reflect on the significance of its central ideas and themes? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents complex ideas through its distinctive use of narrative structure and language. In your response, make close reference to your prescribed text.",
    "How does {text} explore the relationship between its language features and its central ideas to create meaning? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses its distinctive form to represent the complexity of its central ideas and themes. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of its themes through its distinctive use of characterisation. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use repetition to emphasise its central ideas and establish distinctive qualities? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of its central ideas through its distinctive use of language? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the tension between its central ideas through its distinctive use of form and language. In your response, make close reference to your prescribed text.",
    "How does {text} represent the complexity of its themes through its distinctive use of structural features? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses language to represent the significance of its central ideas to the responder. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores its central ideas in ways that challenge the responder to develop a personal interpretation. In your response, make close reference to your prescribed text.",
    "How does {text} use metaphor to establish its distinctive qualities and convey complex ideas? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their understanding of its central ideas and themes? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of its themes through its distinctive use of language and form. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use point of view to shape the responder's personal interpretation of its ideas? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between its distinctive qualities and its central ideas and themes. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language to represent the paradoxes inherent in its central ideas and themes. In your response, make close reference to your prescribed text.",
    "How does {text} explore its central ideas in ways that illuminate its significance as a text? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of its distinctive language features in shaping its meaning? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the complexity of its central ideas through its distinctive use of imagery. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to challenge the responder's understanding of its central ideas? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the tension between its central ideas through its distinctive textual features. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which its distinctive qualities contribute to its overall meaning. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use structure to reflect the complexity of its central ideas and themes? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use characterisation to explore the complexity of its central ideas? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of its distinctive qualities in shaping the responder's understanding. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which its central ideas are expressed through its distinctive language features? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses imagery to represent the complexity of its central ideas and themes. In your response, make close reference to your prescribed text.",
    "Analyse how {text} challenges the responder to reflect on the significance of its distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of its distinctive form in shaping the responder's personal interpretation? In your response, make close reference to your prescribed text.",
    "To what extent does {text} explore the ways in which its distinctive qualities transform the responder's understanding? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses symbolism to represent the complexity of its central ideas and themes. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to illuminate the significance of its distinctive qualities? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the tension between its central ideas through its distinctive use of language and form. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the relationship between its distinctive qualities and the responder's personal interpretation. In your response, make close reference to your prescribed text.",
    "How does {text} use narrative structure to reflect the complexity of its central ideas and themes? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their understanding of its distinctive qualities? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which its distinctive language features shape its meaning. In your response, make close reference to your prescribed text.",
    "How does {text} explore the significance of its central ideas through its distinctive use of language and structure? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses tone and mood to shape the responder's personal interpretation of its themes. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of its distinctive qualities on the responder's understanding. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to explore the complexity of its central ideas? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of its distinctive form in shaping the responder's understanding? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which its distinctive qualities are expressed through language and form. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to represent the enduring significance of its central ideas? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} challenges the responder to reflect on the complexity of its central ideas and distinctive qualities. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which its language both reflects and shapes its central ideas. In your response, make close reference to your prescribed text.",
    "How does {text} explore the impact of its distinctive form on the responder's personal interpretation? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use language to challenge the responder's understanding of its distinctive qualities? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of its central ideas through its distinctive structural features. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language features to illuminate the complexity of its central ideas? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between its distinctive qualities and the responder's personal response. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language to represent the tension between its central ideas and distinctive qualities. In your response, make close reference to your prescribed text.",
    "How does {text} represent the ways in which its distinctive qualities are both expressed and challenged? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reflect on the role of language in shaping its distinctive qualities? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the significance of its distinctive form in shaping the responder's personal interpretation. In your response, make close reference to your prescribed text.",
    "How does {text} use language and form to represent the complexity of its central ideas and distinctive qualities? In your response, make close reference to your prescribed text.",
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
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#CE93D8")
    timer_seconds[0] -= 1
    timer_job[0] = root.after(1000, tick)

def generate_question():
    text = text_var.get()
    while True:
        q = random.choice(all_questions).format(text=text)
        if q != last_question[0]:
            last_question[0] = q
            break
    output_box.config(state=NORMAL)
    output_box.delete("1.0", END)
    output_box.insert(END, q)
    output_box.config(state=DISABLED)
    log_question(user_id, "Mod B", q)
    info_label.config(text="📝 20 marks  |  ⏳ Suggested time: 40 minutes")
    start_timer(40 * 60)

def go_back():
    root.destroy()
    os.system(f"python welcome.py {user_id} \"{username}\"")

# WINDOW
root = Tk()
root.title("Module B - Close Study of Literature")
root.geometry("1280x900")
root.configure(bg="#0a001a")

# BACKGROUND
bg_canvas = Canvas(root, width=1280, height=900,
                   bg="#0a001a", highlightthickness=0)
bg_canvas.place(x=0, y=0)

particles = []
for i in range(100):
    x = random.randint(0, 1280)
    y = random.randint(0, 900)
    size = random.randint(1, 4)
    speed = random.uniform(0.3, 1.5)
    color = random.choice([
        "#9C27B0", "#CE93D8", "#ffffff",
        "#6A1B9A", "#E040FB", "#ba68c8"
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
                              fill="#CE93D8", width=2,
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
main_canvas = Canvas(root, bg="#0a001a", highlightthickness=0)
main_canvas.place(x=0, y=0, relwidth=1, relheight=1)

scrollbar = Scrollbar(root, orient=VERTICAL, command=main_canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)
main_canvas.configure(yscrollcommand=scrollbar.set)

frame = Frame(main_canvas, bg="#0a001a")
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
                fieldbackground="#4a148c",
                background="#4a148c",
                foreground="white",
                bordercolor="#9C27B0",
                lightcolor="#9C27B0",
                darkcolor="#9C27B0",
                borderwidth=3,
                relief="flat",
                padding=10,
                font=("Arial", 13))
style.map("Glow.TCombobox",
          fieldbackground=[("readonly", "#4a148c")],
          foreground=[("readonly", "white")],
          bordercolor=[("focus", "#CE93D8"),
                       ("hover", "#CE93D8")])

# HERO IMAGE
try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 280))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="Module B",
          font=("Arial", 30, "bold"),
          bg="#9C27B0", fg="white",
          width=60, pady=40).pack()

# TOP BANNER
Frame(frame, bg="#4a148c", height=5).pack(fill=X)

# MODULE BADGE
badge_frame = Frame(frame, bg="#0a001a")
badge_frame.pack(pady=(20, 0))
Label(badge_frame, text="◆ MODULE B ◆",
      font=("Arial", 13, "bold"),
      bg="#4a148c", fg="white",
      padx=20, pady=5).pack()

# TITLE
title_label = Label(frame,
                    text="Close Study of Literature",
                    font=("Arial", 30, "bold"),
                    bg="#0a001a", fg="white")
title_label.pack(pady=15)

glow_colors = ["#ffffff", "#CE93D8", "#9C27B0",
               "#CE93D8", "#ffffff"]
glow_index = [0]

def pulse_title():
    color = glow_colors[glow_index[0] % len(glow_colors)]
    title_label.config(fg=color)
    glow_index[0] += 1
    root.after(400, pulse_title)

pulse_title()

Label(frame,
      text="Generate unique Band 6 questions aligned to the NESA Module B rubric",
      font=("Arial", 12),
      bg="#0a001a", fg="#CE93D8").pack(pady=5)

# DIVIDER
divider = Canvas(frame, width=700, height=3,
                 bg="#0a001a", highlightthickness=0)
divider.pack(pady=15)
divider.create_line(0, 1, 700, 1, fill="#9C27B0", width=2)
divider.create_line(250, 1, 450, 1, fill="#CE93D8", width=3)

# INFO CARDS
cards_frame = Frame(frame, bg="#0a001a")
cards_frame.pack(pady=10)

card_data = [
    ("📖", "Close Study", "Deep analysis of\nyour prescribed text"),
    ("🎭", "Distinctives", "Explore unique\ntextual qualities"),
    ("💭", "Personal Response", "Develop your own\ninterpretation"),
]

for icon, title, desc in card_data:
    card = Frame(cards_frame, bg="#1a0033",
                 relief="flat", padx=20, pady=15)
    card.pack(side=LEFT, padx=15)
    Label(card, text=icon, font=("Arial", 24),
          bg="#1a0033", fg="white").pack()
    Label(card, text=title, font=("Arial", 12, "bold"),
          bg="#1a0033", fg="#CE93D8").pack()
    Label(card, text=desc, font=("Arial", 10),
          bg="#1a0033", fg="#a0a0b0",
          justify=CENTER).pack()

# DIVIDER 2
divider2 = Canvas(frame, width=700, height=3,
                  bg="#0a001a", highlightthickness=0)
divider2.pack(pady=15)
divider2.create_line(0, 1, 700, 1, fill="#9C27B0", width=2)

# TEXT DROPDOWN
Label(frame, text="Select Your Prescribed Text:",
      font=("Arial", 13, "bold"),
      bg="#0a001a", fg="white").pack(pady=(10, 8))

text_var = StringVar(value=mod_b_texts[0])
text_dropdown = ttk.Combobox(frame, textvariable=text_var,
                              values=mod_b_texts,
                              font=("Arial", 13),
                              width=45,
                              state="readonly",
                              style="Glow.TCombobox")
text_dropdown.pack(ipady=10)

# MARKS & TIME INFO
Label(frame, text="📝 20 Marks  |  ⏳ Allowed Time: 40 Minutes",
      font=("Arial", 13, "bold"),
      bg="#0a001a", fg="#FFA726").pack(pady=(15, 5))

# INFO LABEL
info_label = Label(frame, text="Generate a question to start the timer",
                   font=("Arial", 12), bg="#0a001a", fg="#a0a0b0")
info_label.pack(pady=(0, 5))

# TIMER LABEL
timer_label = Label(frame, text="",
                    font=("Arial", 22, "bold"),
                    bg="#0a001a", fg="#CE93D8")
timer_label.pack(pady=5)

# GENERATE BUTTON
BTN_WIDTH = 500
BTN_HEIGHT = 65
pulse_size = [0]
pulse_growing = [True]

def draw_gen(color, outline):
    gen_canvas.delete("all")
    gen_canvas.create_rectangle(0, 0, BTN_WIDTH+2, BTN_HEIGHT+2,
                                fill="#0a001a",
                                outline="#4a148c", width=6)
    gen_canvas.create_rectangle(3, 3, BTN_WIDTH-1, BTN_HEIGHT-1,
                                fill=color,
                                outline=outline, width=3)
    gen_canvas.create_text(BTN_WIDTH//2, BTN_HEIGHT//2,
                           text="✦ Generate Question ✦",
                           fill="white",
                           font=("Arial", 15, "bold"))

def pulse_button():
    outline_colors = ["#9C27B0", "#CE93D8", "#ffffff",
                      "#CE93D8", "#9C27B0"]
    if pulse_growing[0]:
        pulse_size[0] += 1
        if pulse_size[0] >= 4:
            pulse_growing[0] = False
    else:
        pulse_size[0] -= 1
        if pulse_size[0] <= 0:
            pulse_growing[0] = True
    color = outline_colors[pulse_size[0] % len(outline_colors)]
    draw_gen("#4a148c", color)
    root.after(100, pulse_button)

def on_enter_gen(e):
    draw_gen("#6A1B9A", "#ffffff")

def on_leave_gen(e):
    draw_gen("#4a148c", "#9C27B0")

def on_click_gen(e):
    generate_question()

Label(frame, bg="#0a001a").pack(pady=10)

gen_canvas = Canvas(frame, width=BTN_WIDTH, height=BTN_HEIGHT,
                    bg="#0a001a", highlightthickness=0,
                    cursor="hand2")
gen_canvas.pack(pady=15)
draw_gen("#4a148c", "#9C27B0")
pulse_button()
gen_canvas.bind("<Enter>", on_enter_gen)
gen_canvas.bind("<Leave>", on_leave_gen)
gen_canvas.bind("<Button-1>", on_click_gen)

# OUTPUT BOX
Label(frame, text="Your Question:",
      font=("Arial", 13, "bold"),
      bg="#0a001a", fg="#CE93D8").pack(pady=(20, 8))

output_box = Text(frame, height=6, width=72,
                  font=("Arial", 13),
                  bg="#1a0033", fg="white",
                  wrap=WORD, padx=20, pady=15,
                  relief="flat",
                  insertbackground="white",
                  state=DISABLED)
output_box.pack(pady=10)

# BOTTOM BUTTONS
btn_row = Frame(frame, bg="#0a001a")
btn_row.pack(pady=25)

# BACK BUTTON
back_canvas = Canvas(btn_row, width=220, height=50,
                     bg="#0a001a", highlightthickness=0,
                     cursor="hand2")
back_canvas.pack(side=LEFT, padx=20)

def draw_back(color):
    back_canvas.delete("all")
    back_canvas.create_rectangle(2, 2, 218, 48,
                                 fill=color,
                                 outline="#9C27B0", width=2)
    back_canvas.create_text(110, 25,
                            text="← Back to Home",
                            fill="white",
                            font=("Arial", 12, "bold"))

def back_enter(e):
    draw_back("#3a1a5c")

def back_leave(e):
    draw_back("#1a0033")

draw_back("#1a0033")
back_canvas.bind("<Enter>", back_enter)
back_canvas.bind("<Leave>", back_leave)
back_canvas.bind("<Button-1>", lambda e: go_back())

# CLEAR BUTTON
clear_canvas = Canvas(btn_row, width=220, height=50,
                      bg="#0a001a", highlightthickness=0,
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
    info_label.config(text="Generate a question to start the timer")

draw_clear("#2d1010")
clear_canvas.bind("<Enter>", clear_enter)
clear_canvas.bind("<Leave>", clear_leave)
clear_canvas.bind("<Button-1>", on_clear_click)

Label(frame, bg="#0a001a", pady=20).pack()

root.mainloop()