from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import random

os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

def open_module(module_file):
    root.destroy()
    os.system(f"python \"{module_file}\"")

root = Tk()
root.title("HSC English Standard Question Generator")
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


try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 350))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(frame, image=hero_photo, border=0).pack()
except Exception as e:
    print("Image error:", e)
    Label(frame, text="HSC English Standard",
          font=("Arial", 30, "bold"),
          bg="#4CAF50", fg="white",
          width=60, pady=40).pack()

title_label = Label(frame, text="",
                    font=("Arial", 26, "bold"),
                    bg="#1a1a2e", fg="#00c8ff")
title_label.pack(pady=25)

full_title = "HSC English Standard Question Generator"
type_index = [0]

def typewriter():
    if type_index[0] <= len(full_title):
        title_label.config(text=full_title[:type_index[0]])
        type_index[0] += 1
        root.after(60, typewriter)
    else:
        pulse_title()

glow_colors = ["#00c8ff", "#80d8ff", "#ffffff", "#80d8ff", "#00c8ff"]
glow_index = [0]

def pulse_title():
    color = glow_colors[glow_index[0] % len(glow_colors)]
    title_label.config(fg=color)
    glow_index[0] += 1
    root.after(300, pulse_title)

typewriter()

Label(frame, text="Select a module below to generate exam questions",
      font=("Arial", 12), bg="#1a1a2e", fg="#a0a0b0").pack()

divider = Canvas(frame, width=700, height=3,
                 bg="#1a1a2e", highlightthickness=0)
divider.pack(pady=20)
divider.create_line(0, 1, 700, 1, fill="#0d47a1", width=2)
divider.create_line(250, 1, 450, 1, fill="#00c8ff", width=3)

Label(frame, text="Choose Your Module:",
      font=("Arial", 16, "bold"),
      bg="#1a1a2e", fg="white").pack(pady=(10, 20))


modules = [
    ("COMMON MODULE", "Texts & Human Experiences", "commonmod.py",
     "#0d47a1", "#1565c0", "#00c8ff", "#00c8ff"),
    ("MODULE A", "Language, Identity & Culture", "Module A.py",
     "#0d47a1", "#1565c0", "#2196F3", "#2196F3"),
    ("MODULE B", "Close Study of Literature", "modb.py",
     "#4a148c", "#6A1B9A", "#9C27B0", "#CE93D8"),
    ("MODULE C", "The Craft of Writing", "#BF360C", "modc.py",
     "#E64A19", "#FF5722", "#FFAB91"),
]


modules = [
    ("COMMON MODULE", "Texts & Human Experiences",   "commonmod.py",  "#0d2137", "#1a3a5c", "#00c8ff"),
    ("MODULE A",      "Language, Identity & Culture","Module A.py",   "#0d2137", "#1a3a5c", "#2196F3"),
    ("MODULE B",      "Close Study of Literature",   "modb.py",       "#1a0033", "#3a1a5c", "#9C27B0"),
    ("MODULE C",      "The Craft of Writing",        "modc.py",       "#2d1000", "#3a1a00", "#FF5722"),
]

BTN_W = 560
BTN_H = 90

module_canvases = []

def make_module_button(parent, mod_label, mod_subtitle, mod_file, bg, hover, outline, row, col):
    c = Canvas(parent, width=BTN_W, height=BTN_H,
               bg="#1a1a2e", highlightthickness=0, cursor="hand2")
    c.grid(row=row, column=col, padx=20, pady=15)

    def draw(fill):
        c.delete("all")
        c.create_rectangle(2, 2, BTN_W-2, BTN_H-2,
                           fill=fill, outline=outline, width=3)
        c.create_text(BTN_W//2, BTN_H//2 - 14,
                      text=mod_label,
                      fill="white",
                      font=("Arial", 14, "bold"))
        c.create_text(BTN_W//2, BTN_H//2 + 16,
                      text=mod_subtitle,
                      fill="#a0c0e0",
                      font=("Arial", 11))

    draw(bg)
    c.bind("<Enter>",    lambda e: draw(hover))
    c.bind("<Leave>",    lambda e: draw(bg))
    c.bind("<Button-1>", lambda e: open_module(mod_file))
    return c

grid_frame = Frame(frame, bg="#1a1a2e")
grid_frame.pack(pady=10)

positions = [(0, 0), (0, 1), (1, 0), (1, 1)]
for i, (mod_label, mod_subtitle, mod_file, bg, hover, outline) in enumerate(modules):
    r, c = positions[i]
    make_module_button(grid_frame, mod_label, mod_subtitle,
                       mod_file, bg, hover, outline, r, c)


divider2 = Canvas(frame, width=700, height=3,
                  bg="#1a1a2e", highlightthickness=0)
divider2.pack(pady=20)
divider2.create_line(0, 1, 700, 1, fill="#0d47a1", width=2)
divider2.create_line(250, 1, 450, 1, fill="#00c8ff", width=3)

Label(frame,
      text="© HSC English Standard Question Generator  |  Powered by Python",
      font=("Arial", 10),
      bg="#1a1a2e", fg="#404060").pack(pady=(5, 30))

root.mainloop()