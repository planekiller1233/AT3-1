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


os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")


common_texts = [
    "All the Light We Cannot See - Anthony Doerr",
    "Vertigo - Amanda Lohrey",
    "Nineteen Eighty-Four - George Orwell",
    "Past the Shallows - Favel Parrett",
    "Rosemary Dobson Collected - Rosemary Dobson",
    "Selected Poems - Kenneth Slessor",
    "Rainbow's End - Jane Harrison",
    "The Crucible - Arthur Miller",
    "The Merchant of Venice - William Shakespeare",
    "I Am Malala - Malala Yousafzai",
    "The Boy Behind the Curtain - Tim Winton",
    "Billy Elliot - Stephen Daldry",
    "Waste Land - Lucy Walker",
    "Go Back to Where You Came From - Ivan O'Mahoney",
]


all_questions = [
    "Analyse how the representation of particular lives in {text} enriches your understanding of the endurance of the human spirit. In your response, make close reference to your prescribed text.",
    "How does {text} explore the anomalies and paradoxes of human behaviour to deepen the responder's understanding of the human condition? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses language to shape representations of individual and collective human experiences. In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge assumptions about the nature of human experience? In your response, make close reference to your prescribed text.",
    "Analyse how the composer of {text} uses language features to represent the complexity of human emotion. In your response, make close reference to your prescribed text.",
    "How does {text} invite the responder to reflect on their own understanding of the human condition? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} portrays the tension between individual identity and collective experience. In your response, make close reference to your prescribed text.",
    "Analyse how the representation of human qualities in {text} enriches your understanding of the world. In your response, make close reference to your prescribed text.",
    "How does {text} use storytelling to reflect particular lives and cultures? In your response, make close reference to your prescribed text.",
    "To what extent does {text} reveal the inconsistencies and contradictions inherent in human nature? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the relationship between context and human experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to challenge the responder's assumptions about human behaviour? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the resilience of individuals in the face of adversity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses narrative voice to shape the responder's understanding of human experience. In your response, make close reference to your prescribed text.",
    "How does {text} explore the role of memory in shaping individual and collective identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} provide insight into the complexities of human motivation? In your response, make close reference to your prescribed text.",
    "Analyse how the portrayal of collective human struggles in {text} deepens your appreciation of the human spirit. In your response, make close reference to your prescribed text.",
    "How does {text} use imagery to represent the emotional complexity of human experience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} challenges the responder to see the world from a different perspective. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the paradoxes of human behaviour to illuminate the nature of the human condition. In your response, make close reference to your prescribed text.",
    "How does the structure of {text} contribute to its exploration of human experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use symbolism to represent the complexities of human emotion? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of adversity on individual and collective identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the tension between personal experience and universal human truths? In your response, make close reference to your prescribed text.",
    "Evaluate how the composer of {text} uses language to position the responder to reflect on human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses characterisation to explore the complexities of human nature. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of culture in shaping human experience and identity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of human connection in times of adversity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses tone to shape the responder's understanding of human experience. In your response, make close reference to your prescribed text.",
    "How does {text} explore the relationship between individual resilience and collective suffering? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the ways in which adversity reveals human character. In your response, make close reference to your prescribed text.",
    "Analyse how the depiction of human struggle in {text} enriches your understanding of the human spirit. In your response, make close reference to your prescribed text.",
    "How does {text} use juxtaposition to highlight the contradictions inherent in human nature? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their understanding of human experience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the impact of social context on individual human experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use metaphor to represent the complexity of human emotion? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses perspective to shape representations of human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the role of storytelling in preserving cultural identity. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which human experience is shaped by historical context? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use irony to illuminate the paradoxes of human behaviour? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the relationship between suffering and human growth. In your response, make close reference to your prescribed text.",
    "How does {text} use contrast to explore the complexities of individual and collective identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} challenges assumptions about the relationship between culture and human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses dialogue to reveal the complexities of human motivation. In your response, make close reference to your prescribed text.",
    "How does {text} represent the ways in which individuals respond to collective trauma? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of personal resilience in the face of adversity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses motif to shape the responder's understanding of human experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use allusion to deepen the responder's understanding of human nature? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the tension between hope and despair in human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which language shapes our understanding of human experience. In your response, make close reference to your prescribed text.",
    "How does {text} use setting to reflect the emotional complexity of human experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reflect on the nature of human resilience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of power on individual and collective human experience. In your response, make close reference to your prescribed text.",
    "How does {text} explore the relationship between memory and identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses form to shape representations of human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which human beings seek meaning in times of adversity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use repetition to emphasise the complexity of human experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the significance of empathy in understanding human experience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the tension between conformity and individuality in human experience. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of compassion in shaping human relationships? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses language to represent the impact of trauma on human identity. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which human beings are shaped by their cultural context. In your response, make close reference to your prescribed text.",
    "How does {text} use foreshadowing to deepen the responder's understanding of human experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider assumptions about human resilience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of human connection in shaping individual identity. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use point of view to shape the responder's understanding of human experience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the relationship between human suffering and personal growth. In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses language to represent the paradoxes inherent in human nature. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which individuals make meaning from collective experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of hope in sustaining the human spirit? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of loss on individual and collective human experience. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to challenge the responder's understanding of human nature? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} explores the tension between personal identity and social expectation. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which human beings are shaped by their experiences of suffering. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use structure to reflect the complexity of human experience? In your response, make close reference to your prescribed text.",
    "To what extent does {text} use characterisation to explore the anomalies of human behaviour? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the significance of cultural identity in shaping human experience. In your response, make close reference to your prescribed text.",
    "How does {text} explore the ways in which human beings find strength in collective experience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses imagery to represent the emotional impact of human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} challenges the responder to reflect on the nature of human connection. In your response, make close reference to your prescribed text.",
    "How does {text} represent the role of courage in sustaining human dignity? In your response, make close reference to your prescribed text.",
    "To what extent does {text} explore the ways in which adversity transforms human identity? In your response, make close reference to your prescribed text.",
    "Analyse how {text} uses symbolism to represent the complexity of human experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to illuminate the significance of human resilience? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} represents the tension between individual freedom and collective responsibility. In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the relationship between human experience and cultural memory. In your response, make close reference to your prescribed text.",
    "How does {text} use narrative structure to reflect the complexities of human nature? In your response, make close reference to your prescribed text.",
    "To what extent does {text} challenge the responder to reconsider their understanding of human suffering? In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the ways in which human beings respond to injustice. In your response, make close reference to your prescribed text.",
    "How does {text} explore the significance of individual experience in shaping collective identity? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} uses tone and mood to shape the responder's understanding of human experience. In your response, make close reference to your prescribed text.",
    "Analyse how {text} represents the impact of social inequality on human experience. In your response, make close reference to your prescribed text.",
    "How does the composer of {text} use language to explore the complexities of human motivation? In your response, make close reference to your prescribed text.",
    "To what extent does {text} illuminate the role of identity in shaping human experience? In your response, make close reference to your prescribed text.",
    "Analyse how {text} explores the ways in which human beings make sense of their experiences. In your response, make close reference to your prescribed text.",
    "How does {text} use language features to represent the enduring nature of the human spirit? In your response, make close reference to your prescribed text.",
    "Evaluate how {text} challenges the responder to reflect on the complexities of human nature and experience. In your response, make close reference to your prescribed text.",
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
        timer_label.config(text=f"⏱ {time_str} remaining", fg="#00c8ff")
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
    log_question(user_id, "Common Module", q)
    info_label.config(text="📝 20 marks  |  ⏳ Suggested time: 40 minutes")
    start_timer(40 * 60)


root = Tk()
root.title("Common Module - Texts and Human Experiences")
root.geometry("1280x900")
root.configure(bg="#1a1a2e")


bg_canvas = Canvas(root, width=1280, height=900,
                   bg="#1a1a2e", highlightthickness=0)
bg_canvas.place(x=0, y=0)


particles = []
for i in range(80):
    x = random.randint(0, 1280)
    y = random.randint(0, 900)
    size = random.randint(1, 4)
    speed = random.uniform(0.3, 1.5)
    color = random.choice(["#00c8ff", "#80d8ff", "#ffffff",
                           "#ff9800", "#ffcc02", "#00e676"])
    particles.append([x, y, size, speed, color])


stars = []
for i in range(5):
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
                              fill="white", width=2,
                              tags="stars")
        bg_canvas.create_line(x, y, x+length//2, y+10,
                              fill="#80d8ff", width=1,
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

main_canvas = Canvas(root, bg="#1a1a2e", highlightthickness=0)
main_canvas.place(x=0, y=0, relwidth=1, relheight=1)


scrollbar = Scrollbar(root, orient=VERTICAL, command=main_canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)
main_canvas.configure(yscrollcommand=scrollbar.set)


frame = Frame(main_canvas, bg="#1a1a2e")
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
                fieldbackground="#0d47a1",
                background="#0d47a1",
                foreground="white",
                bordercolor="#00c8ff",
                lightcolor="#00c8ff",
                darkcolor="#00c8ff",
                borderwidth=3,
                relief="flat",
                padding=10,
                font=("Arial", 13))
style.map("Glow.TCombobox",
          fieldbackground=[("readonly", "#0d47a1")],
          foreground=[("readonly", "white")],
          bordercolor=[("focus", "#80d8ff"),
                       ("hover", "#80d8ff")])


try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 250))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="Common Module",
          font=("Arial", 30, "bold"),
          bg="#4CAF50", fg="white",
          width=60, pady=40).pack()


# MODULE BADGE
Label(frame, text="● COMMON MODULE",
      font=("Arial", 11, "bold"),
      bg="#1a1a2e", fg="#00c8ff").pack(pady=(20, 0))


# TITLE
title_label = Label(frame,
                    text="Texts and Human Experiences",
                    font=("Arial", 28, "bold"),
                    bg="#1a1a2e", fg="white")
title_label.pack(pady=10)


glow_colors = ["#ffffff", "#80d8ff", "#00c8ff", "#80d8ff", "#ffffff"]
glow_index = [0]


def pulse_title():
    color = glow_colors[glow_index[0] % len(glow_colors)]
    title_label.config(fg=color)
    glow_index[0] += 1
    root.after(400, pulse_title)


pulse_title()


Label(frame,
      text="Generate unique Band 6 questions based on the NESA rubric",
      font=("Arial", 12),
      bg="#1a1a2e", fg="#a0a0b0").pack(pady=5)


Label(frame, text="─" * 60,
      bg="#1a1a2e", fg="#0d47a1").pack(pady=10)


# INFO CARDS
cards_frame = Frame(frame, bg="#1a1a2e")
cards_frame.pack(pady=10)


card_data = [
    ("📖", "Texts", "Explore how texts\nreflect human lives"),
    ("🧠", "Human Experience", "Examine individual\nand collective lives"),
    ("✨", "Anomalies", "Analyse the paradoxes\nof human behaviour"),
]


for icon, title, desc in card_data:
    card = Frame(cards_frame, bg="#0d1b3e",
                 relief="flat", padx=20, pady=15)
    card.pack(side=LEFT, padx=15)
    Label(card, text=icon, font=("Arial", 24),
          bg="#0d1b3e", fg="white").pack()
    Label(card, text=title, font=("Arial", 12, "bold"),
          bg="#0d1b3e", fg="#00c8ff").pack()
    Label(card, text=desc, font=("Arial", 10),
          bg="#0d1b3e", fg="#a0a0b0",
          justify=CENTER).pack()


Label(frame, text="─" * 60,
      bg="#1a1a2e", fg="#0d47a1").pack(pady=10)


# TEXT DROPDOWN
Label(frame, text="Select Your Text:",
      font=("Arial", 13, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(10, 8))


text_var = StringVar(value=common_texts[0])
text_dropdown = ttk.Combobox(frame, textvariable=text_var,
                              values=common_texts,
                              font=("Arial", 13),
                              width=45,
                              state="readonly",
                              style="Glow.TCombobox")
text_dropdown.pack(ipady=10)


# MARKS & TIME INFO
Label(frame, text="📝 20 Marks  |  ⏳ Allowed Time: 40 Minutes",
      font=("Arial", 13, "bold"),
      bg="#1a1a2e", fg="#FFA726").pack(pady=(15, 5))


# INFO LABEL
info_label = Label(frame, text="Generate a question to start the timer",
                   font=("Arial", 12), bg="#1a1a2e", fg="#a0a0b0")
info_label.pack(pady=(0, 5))


# TIMER LABEL
timer_label = Label(frame, text="",
                    font=("Arial", 22, "bold"),
                    bg="#1a1a2e", fg="#00c8ff")
timer_label.pack(pady=5)


# GENERATE BUTTON
BTN_WIDTH = 500
BTN_HEIGHT = 60
pulse_size = [0]
pulse_growing = [True]


def draw_gen(color, outline):
    gen_canvas.delete("all")
    gen_canvas.create_rectangle(0, 0, BTN_WIDTH+2, BTN_HEIGHT+2,
                                fill="#001a33",
                                outline="#004080", width=6)
    gen_canvas.create_rectangle(3, 3, BTN_WIDTH-1, BTN_HEIGHT-1,
                                fill=color,
                                outline=outline, width=3)
    gen_canvas.create_text(BTN_WIDTH//2, BTN_HEIGHT//2,
                           text="✦ Generate Question ✦",
                           fill="white",
                           font=("Arial", 15, "bold"))


def pulse_button():
    outline_colors = ["#00c8ff", "#80d8ff", "#ffffff",
                      "#80d8ff", "#00c8ff"]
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


def on_enter(e):
    draw_gen("#1565c0", "#ffffff")


def on_leave(e):
    draw_gen("#0d47a1", "#00c8ff")


def on_click(e):
    generate_question()


Label(frame, bg="#1a1a2e").pack(pady=10)


gen_canvas = Canvas(frame, width=BTN_WIDTH, height=BTN_HEIGHT,
                    bg="#1a1a2e", highlightthickness=0,
                    cursor="hand2")
gen_canvas.pack(pady=15)
draw_gen("#0d47a1", "#00c8ff")
pulse_button()
gen_canvas.bind("<Enter>", on_enter)
gen_canvas.bind("<Leave>", on_leave)
gen_canvas.bind("<Button-1>", on_click)


# OUTPUT BOX
Label(frame, text="Your Question:",
      font=("Arial", 13, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(20, 8))


output_box = Text(frame, height=6, width=70,
                  font=("Arial", 13),
                  bg="#0d1b3e", fg="white",
                  wrap=WORD, padx=15, pady=15,
                  relief="flat",
                  state=DISABLED)
output_box.pack(pady=10)


btn_row = Frame(frame, bg="#1a1a2e")
btn_row.pack(pady=25)


def go_back():
    root.destroy()
    os.system(f"python welcome.py {user_id} \"{username}\"")


back_canvas = Canvas(btn_row, width=220, height=50,
                     bg="#1a1a2e", highlightthickness=0,
                     cursor="hand2")
back_canvas.pack(side=LEFT, padx=20)


def draw_back(color):
    back_canvas.delete("all")
    back_canvas.create_rectangle(2, 2, 218, 48,
                                 fill=color,
                                 outline="#00c8ff", width=2)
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


clear_canvas = Canvas(btn_row, width=220, height=50,
                      bg="#1a1a2e", highlightthickness=0,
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


Label(frame, bg="#1a1a2e", pady=20).pack()


root.mainloop()

