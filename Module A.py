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

root= None
text_var= None
output_box= None
gen_canvas= None
back_canvas= None


os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

mod_a_texts = [
    "The Penguin Henry Lawson Short Stories - Henry Lawson",
    "Small Island - Andrea Levy",
    "Contemporary Asian Australian Poets",
    "Inside My Mother - Ali Cobby Eckermann",
    "Summer of the Seventeenth Doll - Ray Lawler",
    "Pygmalion - Bernard Shaw",
    "Shafana and Aunt Sarrinah - Alana Valentine",
    "Unpolished Gem - Alice Pung",
    "One Night the Moon - Rachel Perkins",
    "The Castle - Rob Sitch",
    "Reindeer in my Saami Heart - Janet Merewether",
]

all_questions = [
    "Analyse how {text} uses language to shape representations of individual and cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} challenge assumptions about cultural identity and belonging? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between language and cultural identity. In your response, make close reference to your prescribed text.",
    "To what extent does {text} reinforce or disrupt prevailing assumptions about identity and culture? In your response, make close reference to your prescribed text.",
    "Analyse how the composer of {text} uses language to affirm or challenge cultural stereotypes. In your response, make close reference to your prescribed text.",
    "How does {text} explore the tension between individual identity and cultural expectation? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the impact of culture on individual and collective identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language features to challenge prevailing assumptions about belonging. In your response, make close reference to your prescribed text.",
    "How does {text} represent the ways in which language shapes cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} explore the complexities of cultural identity and belonging? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses characterisation to represent the tension between cultural identity and individual experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to disrupt assumptions about cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the role of language in shaping cultural perceptions. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the impact of cultural context on individual identity. In your response, make close reference to your prescribed text.",
    "How does {text} use imagery to represent the complexities of cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider assumptions about culture and identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the tension between cultural belonging and individual freedom. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use narrative voice to shape representations of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between language and individual self-perception. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses symbolism to represent the complexities of cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} represent the ways in which cultural assumptions shape individual experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of cultural identity in shaping human experience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses tone to shape the responder's understanding of cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the role of language in challenging cultural stereotypes? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the impact of cultural expectations on individual identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses structure to reflect the complexities of cultural identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to explore the relationship between culture and belonging? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge assumptions about the role of language in shaping identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which individuals navigate competing cultural identities. In your response, make close reference to your prescribed text.",
    "How does {text} use juxtaposition to highlight the tensions between cultural identity and individual experience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the significance of language in shaping cultural perceptions and identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses dialogue to reveal the complexities of cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} represent the impact of migration and displacement on cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of storytelling in preserving cultural identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses motif to shape the responder's understanding of cultural identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to represent the experience of cultural displacement? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the tension between cultural tradition and individual modernity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which language reflects cultural values and attitudes. In your response, make close reference to your prescribed text.",
    "How does {text} use setting to reflect the complexities of cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reflect on the nature of cultural belonging? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of racism and prejudice on individual and cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the relationship between cultural memory and individual identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses form to shape representations of cultural identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which individuals assert their cultural identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use repetition to emphasise the significance of cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of language in shaping cultural belonging? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the tension between cultural assimilation and individual identity. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of family in shaping cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses language to represent the impact of cultural conflict on individual identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which cultural identity is shaped by historical context. In your response, make close reference to your prescribed text.",
    "How does {text} use metaphor to represent the complexities of cultural identity and belonging? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider assumptions about cultural belonging? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of cultural heritage in shaping individual identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use point of view to shape the responder's understanding of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between cultural identity and social expectation. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language to represent the paradoxes inherent in cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which individuals make meaning from their cultural experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of language in sustaining cultural identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of cultural marginalisation on individual identity. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to challenge the responder's understanding of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the tension between cultural identity and social assimilation. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which cultural identity is shaped by language and experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use structure to reflect the complexity of cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use characterisation to explore the tensions within cultural identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of place in shaping cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which cultural identity is expressed through language? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses imagery to represent the emotional impact of cultural displacement. In your response, make close reference to your prescribed text.",
    "Analyse how {text} challenges the responder to reflect on the nature of cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of resistance in shaping cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} explore the ways in which cultural identity transforms individual experience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses symbolism to represent the complexity of cultural belonging. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to illuminate the significance of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the tension between cultural identity and personal freedom. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the relationship between cultural experience and individual identity. In your response, make close reference to your prescribed text.",
    "How does {text} use narrative structure to reflect the complexities of cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their understanding of cultural belonging? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which cultural identity shapes human relationships. In your response, make close reference to your prescribed text.",
    "How does {text} explore the significance of language in shaping cultural and individual identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses tone and mood to shape the responder's understanding of cultural identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of cultural difference on individual experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to explore the complexities of cultural belonging? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of language in shaping cultural and individual identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which cultural identity is contested and negotiated. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to represent the enduring nature of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} challenges the responder to reflect on the complexities of cultural identity and experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which language both reflects and shapes cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the impact of intergenerational conflict on cultural identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use language to challenge assumptions about cultural belonging and identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of community in shaping cultural identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language features to illuminate the complexities of cultural identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between personal experience and cultural identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language to represent the tension between cultural identity and personal aspiration. In your response, make close reference to your prescribed text.",
    "How does {text} represent the ways in which cultural identity is both inherited and constructed? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reflect on the role of language in shaping cultural identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the significance of voice in asserting cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} use language and form to represent the complexities of cultural identity and belonging? In your response, make close reference to your prescribed text.",
]

last_question=[None]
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
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#64B5F6")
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
    log_question(user_id, "Module A", q)
    info_label.config(text="📝 20 marks  |  ⏳ Suggested time: 40 minutes")
    start_timer(40 * 60)
    
def go_back():
    root.destroy()
    os.system(f"python welcome.py {user_id} \"{username}\"")
    

root = Tk()
root.title("Module A - Language Identity and Culture")
root.geometry("1280x900")
root.configure(bg="#0a0a1a")

bg_canvas = Canvas(root, width=1280, height=900,
                   bg="#0a0a1a", highlightthickness=0)
bg_canvas.place(x=0, y=0)

particles = []
for i in range(100):
    x = random.randint(0, 1280)
    y = random.randint(0, 900)
    size = random.randint(1, 4)
    speed = random.uniform(0.3, 1.5)
    color = random.choice([
        "#2196F3", "#64B5F6", "#ffffff",
        "#1565c0", "#82b1ff", "#00c8ff"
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
                              fill="#64B5F6", width=2,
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

main_canvas = Canvas(root, bg="#0a0a1a", highlightthickness=0)
main_canvas.place(x=0, y=0, relwidth=1, relheight=1)

scrollbar = Scrollbar(root, orient=VERTICAL, command=main_canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)
main_canvas.configure(yscrollcommand=scrollbar.set)

frame = Frame(main_canvas, bg="#0a0a1a")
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

style = ttk.Style()
style.theme_use("clam")
style.configure("Glow.TCombobox",
                fieldbackground="#0d47a1",
                background="#0d47a1",
                foreground="white",
                bordercolor="#2196F3",
                lightcolor="#2196F3",
                darkcolor="#2196F3",
                borderwidth=3,
                relief="flat",
                padding=10,
                font=("Arial", 13))
style.map("Glow.TCombobox",
          fieldbackground=[("readonly", "#0d47a1")],
          foreground=[("readonly", "white")],
          bordercolor=[("focus", "#64B5F6"),
                       ("hover", "#64B5F6")])

try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 280))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="Module A",
          font=("Arial", 30, "bold"),
          bg="#2196F3", fg="white",
          width=60, pady=40).pack()


Frame(frame, bg="#0d47a1", height=5).pack(fill=X)


badge_frame = Frame(frame, bg="#0a0a1a")
badge_frame.pack(pady=(20, 0))
Label(badge_frame, text="◆ MODULE A ◆",
      font=("Arial", 13, "bold"),
      bg="#0d47a1", fg="white",
      padx=20, pady=5).pack()


title_label = Label(frame,
                    text="Language, Identity and Culture",
                    font=("Arial", 30, "bold"),
                    bg="#0a0a1a", fg="white")
title_label.pack(pady=15)

glow_colors = ["#ffffff", "#64B5F6", "#2196F3",
               "#64B5F6", "#ffffff"]
glow_index = [0]

def pulse_title():
    color = glow_colors[glow_index[0] % len(glow_colors)]
    title_label.config(fg=color)
    glow_index[0] += 1
    root.after(400, pulse_title)

pulse_title()

Label(frame,
      text="Generate unique Band 6 questions aligned to the NESA Module A rubric",
      font=("Arial", 12),
      bg="#0a0a1a", fg="#64B5F6").pack(pady=5)


divider = Canvas(frame, width=700, height=3,
                 bg="#0a0a1a", highlightthickness=0)
divider.pack(pady=15)
divider.create_line(0, 1, 700, 1, fill="#2196F3", width=2)
divider.create_line(250, 1, 450, 1, fill="#64B5F6", width=3)

# INFO CARDS
cards_frame = Frame(frame, bg="#0a0a1a")
cards_frame.pack(pady=10)

card_data = [
    ("📚", "Identity", "Explore how texts\nshape self-perception"),
    ("🌍", "Culture", "Examine cultural\nperspectives"),
    ("✍️", "Language", "Analyse how language\nshapes meaning"),
]

for icon, title, desc in card_data:
    card = Frame(cards_frame, bg="#0d1b3e",
                 relief="flat", padx=20, pady=15)
    card.pack(side=LEFT, padx=15)
    Label(card, text=icon, font=("Arial", 24),
          bg="#0d1b3e", fg="white").pack()
    Label(card, text=title, font=("Arial", 12, "bold"),
          bg="#0d1b3e", fg="#64B5F6").pack()
    Label(card, text=desc, font=("Arial", 10),
          bg="#0d1b3e", fg="#a0a0b0",
          justify=CENTER).pack()

divider2 = Canvas(frame, width=700, height=3,
                  bg="#0a0a1a", highlightthickness=0)
divider2.pack(pady=15)
divider2.create_line(0, 1, 700, 1, fill="#2196F3", width=2)


Label(frame, text="Select Your Prescribed Text:",
      font=("Arial", 13, "bold"),
      bg="#0a0a1a", fg="white").pack(pady=(10, 8))

text_var = StringVar(value=mod_a_texts[0])
text_dropdown = ttk.Combobox(frame, textvariable=text_var,
                              values=mod_a_texts,
                              font=("Arial", 13),
                              width=45,
                              state="readonly",
                              style="Glow.TCombobox")
text_dropdown.pack(ipady=10)

Label(frame, text="📝 20 Marks  |  ⏳ Allowed Time: 40 Minutes",
      font=("Arial", 13, "bold"),
      bg="#0a0a1a", fg="#FFA726").pack(pady=(15, 5))

info_label = Label(frame, text="Generate a question to start the timer",
                   font=("Arial", 12), bg="#0a0a1a", fg="#a0a0b0")
info_label.pack(pady=(0, 5))


timer_label = Label(frame, text="",
                    font=("Arial", 22, "bold"),
                    bg="#0a0a1a", fg="#64B5F6")
timer_label.pack(pady=5)

BTN_WIDTH = 500
BTN_HEIGHT = 65
pulse_size = [0]
pulse_growing = [True]

def draw_gen(color, outline):
    gen_canvas.delete("all")
    gen_canvas.create_rectangle(0, 0, BTN_WIDTH+2, BTN_HEIGHT+2,
                                fill="#001133",
                                outline="#1565c0", width=6)
    gen_canvas.create_rectangle(3, 3, BTN_WIDTH-1, BTN_HEIGHT-1,
                                fill=color,
                                outline=outline, width=3)
    gen_canvas.create_text(BTN_WIDTH//2, BTN_HEIGHT//2,
                           text="✦ Generate Question ✦",
                           fill="white",
                           font=("Arial", 15, "bold"))

def pulse_button():
    outline_colors = ["#2196F3", "#64B5F6", "#ffffff",
                      "#64B5F6", "#2196F3"]
    if pulse_growing[0]:
        pulse_size[0] += 1
        if pulse_size[0] >= 4:
            pulse_growing[0] = False
    else:
        pulse_size[0] -= 1
        if pulse_size[0] <= 0:
            pulse_growing[0] = True
    color = outline_colors[pulse_size[0] % len(outline_colors)]
    draw_gen("#0d47a1", color)
    root.after(100, pulse_button)

def on_enter_gen(e):
    draw_gen("#1565c0", "#ffffff")

def on_leave_gen(e):
    draw_gen("#0d47a1", "#2196F3")

def on_click_gen(e):
    generate_question()

Label(frame, bg="#0a0a1a").pack(pady=5)

gen_canvas = Canvas(frame, width=BTN_WIDTH, height=BTN_HEIGHT,
                    bg="#0a0a1a", highlightthickness=0,
                    cursor="hand2")
gen_canvas.pack(pady=15)
draw_gen("#0d47a1", "#2196F3")
pulse_button()
gen_canvas.bind("<Enter>", on_enter_gen)
gen_canvas.bind("<Leave>", on_leave_gen)
gen_canvas.bind("<Button-1>", on_click_gen)

Label(frame, text="Your Question:",
      font=("Arial", 13, "bold"),
      bg="#0a0a1a", fg="#64B5F6").pack(pady=(20, 8))

output_box = Text(frame, height=6, width=72,
                  font=("Arial", 13),
                  bg="#0d1b3e", fg="white",
                  wrap=WORD, padx=20, pady=15,
                  relief="flat",
                  insertbackground="white",
                  state=DISABLED)
output_box.pack(pady=10)

btn_row = Frame(frame, bg="#0a0a1a")
btn_row.pack(pady=25)

# BACK BUTTON
back_canvas = Canvas(btn_row, width=220, height=50,
                     bg="#0a0a1a", highlightthickness=0,
                     cursor="hand2")
back_canvas.pack(side=LEFT, padx=20)

def draw_back(color):
    back_canvas.delete("all")
    back_canvas.create_rectangle(2, 2, 218, 48,
                                 fill=color,
                                 outline="#2196F3", width=2)
    back_canvas.create_text(110, 25,
                            text="← Back to Home",
                            fill="white",
                            font=("Arial", 12, "bold"))

def back_enter(e):
    draw_back("#1a3a5c")

def back_leave(e):
    draw_back("#0d2137")

draw_back("#0d2137")
back_canvas.bind("<Enter>", back_enter)
back_canvas.bind("<Leave>", back_leave)
back_canvas.bind("<Button-1>", lambda e: go_back())

# CLEAR BUTTON
clear_canvas = Canvas(btn_row, width=220, height=50,
                      bg="#0a0a1a", highlightthickness=0,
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

Label(frame, bg="#0a0a1a", pady=20).pack()

root.mainloop()








    


