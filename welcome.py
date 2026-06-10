from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random
import os
import sys
from database import get_attempts_by_module, get_attempts, get_total_attempts

os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

user_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
username = sys.argv[2] if len(sys.argv) > 2 else "Student"

def open_module(module_file):
    root.destroy()
    os.system(f"python \"{module_file}\" {user_id} \"{username}\"")

def go_logout():
    root.destroy()
    os.system("python login.py")

root = Tk()
root.title(f"Welcome, {username}")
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

# HERO IMAGE
try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 220))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="HSC English Standard",
          font=("Arial", 30, "bold"),
          bg="#4CAF50", fg="white",
          width=60, pady=40).pack()

# WELCOME
Label(frame, text=f"👋 Welcome back, {username}!",
      font=("Arial", 26, "bold"),
      bg="#1a1a2e", fg="#00c8ff").pack(pady=(25, 5))

Label(frame, text="Here is your progress so far",
      font=("Arial", 13),
      bg="#1a1a2e", fg="#a0a0b0").pack(pady=(0, 20))

# DIVIDER
divider = Canvas(frame, width=700, height=3,
                 bg="#1a1a2e", highlightthickness=0)
divider.pack(pady=10)
divider.create_line(0, 1, 700, 1, fill="#0d47a1", width=2)
divider.create_line(250, 1, 450, 1, fill="#00c8ff", width=3)

# TOTAL
total = get_total_attempts(user_id)
Label(frame, text=f"✅ Total Questions Attempted: {total}",
      font=("Arial", 14, "bold"),
      bg="#1a1a2e", fg="#00e676").pack(pady=(15, 5))

# PROGRESS BARS
Label(frame, text="📊 Questions Attempted by Module",
      font=("Arial", 15, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(15, 10))

attempts = get_attempts_by_module(user_id)

modules_config = [
    ("Common Module", "#00c8ff"),
    ("Module A",      "#2196F3"),
    ("Module B",      "#9C27B0"),
    ("Module C",      "#FF5722"),
]

progress_frame = Frame(frame, bg="#1a1a2e")
progress_frame.pack(pady=10, padx=80, fill=X)

for mod_name, color in modules_config:
    count = attempts.get(mod_name, 0)
    pct = min(count / 20, 1.0)

    row = Frame(progress_frame, bg="#1a1a2e")
    row.pack(fill=X, pady=8)

    Label(row, text=mod_name,
          font=("Arial", 11, "bold"),
          bg="#1a1a2e", fg="white",
          width=20, anchor="w").pack(side=LEFT)

    bar_bg = Canvas(row, width=500, height=28,
                    bg="#0d1b3e", highlightthickness=0)
    bar_bg.pack(side=LEFT, padx=10)

    bar_w = int(500 * pct)
    if bar_w > 0:
        bar_bg.create_rectangle(0, 0, bar_w, 28,
                                fill=color, outline="")
    bar_bg.create_rectangle(0, 0, 500, 28,
                            fill="", outline="#0d47a1", width=1)
    bar_bg.create_text(250, 14,
                       text=f"{count} question{'s' if count != 1 else ''} attempted",
                       fill="white", font=("Arial", 10))

    Label(row, text=str(count),
          font=("Arial", 11, "bold"),
          bg="#1a1a2e", fg=color,
          width=4).pack(side=LEFT)

# DIVIDER 2
divider2 = Canvas(frame, width=700, height=3,
                  bg="#1a1a2e", highlightthickness=0)
divider2.pack(pady=15)
divider2.create_line(0, 1, 700, 1, fill="#0d47a1", width=2)
divider2.create_line(250, 1, 450, 1, fill="#00c8ff", width=3)

# MODULE BUTTONS
Label(frame, text="Choose Your Module:",
      font=("Arial", 16, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(10, 20))

modules = [
    ("COMMON MODULE", "Texts & Human Experiences",    "commonmod.py", "#0d2137", "#1a3a5c", "#00c8ff"),
    ("MODULE A",      "Language, Identity & Culture", "Module A.py",      "#0d2137", "#1a3a5c", "#2196F3"),
    ("MODULE B",      "Close Study of Literature",    "modb.py",      "#1a0033", "#3a1a5c", "#9C27B0"),
    ("MODULE C",      "The Craft of Writing",         "modc.py",      "#2d1000", "#3a1a00", "#FF5722"),
]

BTN_W = 560
BTN_H = 90

grid_frame = Frame(frame, bg="#1a1a2e")
grid_frame.pack(pady=10)

positions = [(0, 0), (0, 1), (1, 0), (1, 1)]

def make_module_button(parent, mod_label, mod_subtitle,
                       mod_file, bg, hover, outline, row, col):
    c = Canvas(parent, width=BTN_W, height=BTN_H,
               bg="#1a1a2e", highlightthickness=0, cursor="hand2")
    c.grid(row=row, column=col, padx=20, pady=15)

    def draw(fill):
        c.delete("all")
        c.create_rectangle(2, 2, BTN_W-2, BTN_H-2,
                           fill=fill, outline=outline, width=3)
        c.create_text(BTN_W//2, BTN_H//2 - 14,
                      text=mod_label,
                      fill="white", font=("Arial", 14, "bold"))
        c.create_text(BTN_W//2, BTN_H//2 + 16,
                      text=mod_subtitle,
                      fill="#a0c0e0", font=("Arial", 11))

    draw(bg)
    c.bind("<Enter>",    lambda e: draw(hover))
    c.bind("<Leave>",    lambda e: draw(bg))
    c.bind("<Button-1>", lambda e: open_module(mod_file))

for i, (mod_label, mod_subtitle, mod_file, bg, hover, outline) in enumerate(modules):
    r, c = positions[i]
    make_module_button(grid_frame, mod_label, mod_subtitle,
                       mod_file, bg, hover, outline, r, c)

# DIVIDER 3
divider3 = Canvas(frame, width=700, height=3,
                  bg="#1a1a2e", highlightthickness=0)
divider3.pack(pady=20)
divider3.create_line(0, 1, 700, 1, fill="#0d47a1", width=2)

# RECENT QUESTIONS
Label(frame, text="🕐 Recent Questions",
      font=("Arial", 15, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(10, 10))

recent = get_attempts(user_id)[:5]

if recent:
    for mod, question, attempted_at in recent:
        q_frame = Frame(frame, bg="#0d1b3e", padx=15, pady=10)
        q_frame.pack(fill=X, padx=80, pady=4)
        Label(q_frame, text=mod,
              font=("Arial", 10, "bold"),
              bg="#0d1b3e", fg="#00c8ff").pack(anchor="w")
        Label(q_frame,
              text=question[:120] + "..." if len(question) > 120 else question,
              font=("Arial", 10),
              bg="#0d1b3e", fg="#d0d0d0",
              wraplength=900, justify=LEFT).pack(anchor="w")
        Label(q_frame, text=attempted_at,
              font=("Arial", 9),
              bg="#0d1b3e", fg="#606080").pack(anchor="w")
else:
    Label(frame,
          text="No questions attempted yet. Pick a module above to get started!",
          font=("Arial", 12),
          bg="#1a1a2e", fg="#a0a0b0").pack(pady=10)

# LOGOUT BUTTON
logout_canvas = Canvas(frame, width=180, height=45,
                       bg="#1a1a2e", highlightthickness=0,
                       cursor="hand2")
logout_canvas.pack(pady=30)

def draw_logout(color):
    logout_canvas.delete("all")
    logout_canvas.create_rectangle(2, 2, 178, 43,
                                   fill=color,
                                   outline="#f44336", width=2)
    logout_canvas.create_text(90, 22, text="⏻ Log Out",
                              fill="white",
                              font=("Arial", 12, "bold"))

def logout_enter(e): draw_logout("#4a1a1a")
def logout_leave(e): draw_logout("#2d1010")

draw_logout("#2d1010")
logout_canvas.bind("<Enter>", logout_enter)
logout_canvas.bind("<Leave>", logout_leave)
logout_canvas.bind("<Button-1>", lambda e: go_logout())

Label(frame, bg="#1a1a2e", pady=10).pack()

root.mainloop()