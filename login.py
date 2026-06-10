from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random
import os
from database import register_user, login_user

os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

def do_login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    if not username or not password:
        show_message("Please enter both username and password.", "#f44336")
        return
    success, result = login_user(username, password)
    if success:
        root.destroy()
        os.system(f"python welcome.py {result['id']} \"{result['username']}\"")
    else:
        show_message(result, "#f44336")

def do_signup():
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    if not username or not password:
        show_message("Please enter both username and password.", "#f44336")
        return
    if len(password) < 4:
        show_message("Password must be at least 4 characters.", "#f44336")
        return
    success, msg = register_user(username, password)
    if success:
        show_message(msg + " You can now log in.", "#00e676")
    else:
        show_message(msg, "#f44336")

def show_message(msg, color):
    msg_label.config(text=msg, fg=color)

# WINDOW
root = Tk()
root.title("HSC English Standard - Login")
root.geometry("1280x900")
root.configure(bg="#1a1a2e")

# BACKGROUND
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

# HERO IMAGE
try:
    hero_img = Image.open("heroimage.jpeg")
    hero_img = hero_img.resize((1280, 300))
    hero_photo = ImageTk.PhotoImage(hero_img)
    Label(root, image=hero_photo, border=0).place(x=0, y=0)
except Exception as e:
    print("Image error:", e)

# LOGIN CARD
card = Frame(root, bg="#0d1b3e", padx=50, pady=40)
card.place(relx=0.5, rely=0.62, anchor="center")

Label(card, text="🎓 HSC English Standard",
      font=("Arial", 18, "bold"),
      bg="#0d1b3e", fg="#00c8ff").pack(pady=(0, 5))

Label(card, text="Question Generator",
      font=("Arial", 13),
      bg="#0d1b3e", fg="#80d8ff").pack(pady=(0, 25))

Label(card, text="Username",
      font=("Arial", 11, "bold"),
      bg="#0d1b3e", fg="white").pack(anchor="w")

username_entry = Entry(card, font=("Arial", 13),
                       bg="#0a2a4a", fg="white",
                       insertbackground="white",
                       relief="flat", width=30)
username_entry.pack(ipady=8, pady=(3, 15), fill=X)

Label(card, text="Password",
      font=("Arial", 11, "bold"),
      bg="#0d1b3e", fg="white").pack(anchor="w")

password_entry = Entry(card, font=("Arial", 13),
                       bg="#0a2a4a", fg="white",
                       insertbackground="white",
                       relief="flat", width=30,
                       show="●")
password_entry.pack(ipady=8, pady=(3, 20), fill=X)

msg_label = Label(card, text="",
                  font=("Arial", 10),
                  bg="#0d1b3e", fg="#f44336")
msg_label.pack(pady=(0, 10))

btn_row = Frame(card, bg="#0d1b3e")
btn_row.pack(fill=X)

login_canvas = Canvas(btn_row, width=160, height=45,
                      bg="#0d1b3e", highlightthickness=0,
                      cursor="hand2")
login_canvas.pack(side=LEFT, padx=(0, 15))

def draw_login(color):
    login_canvas.delete("all")
    login_canvas.create_rectangle(2, 2, 158, 43,
                                  fill=color,
                                  outline="#00c8ff", width=2)
    login_canvas.create_text(80, 22, text="→ Login",
                             fill="white",
                             font=("Arial", 12, "bold"))

def login_enter(e): draw_login("#1a3a5c")
def login_leave(e): draw_login("#0d2137")

draw_login("#0d2137")
login_canvas.bind("<Enter>", login_enter)
login_canvas.bind("<Leave>", login_leave)
login_canvas.bind("<Button-1>", lambda e: do_login())
password_entry.bind("<Return>", lambda e: do_login())

signup_canvas = Canvas(btn_row, width=160, height=45,
                       bg="#0d1b3e", highlightthickness=0,
                       cursor="hand2")
signup_canvas.pack(side=LEFT)

def draw_signup(color):
    signup_canvas.delete("all")
    signup_canvas.create_rectangle(2, 2, 158, 43,
                                   fill=color,
                                   outline="#00e676", width=2)
    signup_canvas.create_text(80, 22, text="+ Sign Up",
                              fill="white",
                              font=("Arial", 12, "bold"))

def signup_enter(e): draw_signup("#1a3a2a")
def signup_leave(e): draw_signup("#0d2010")

draw_signup("#0d2010")
signup_canvas.bind("<Enter>", signup_enter)
signup_canvas.bind("<Leave>", signup_leave)
signup_canvas.bind("<Button-1>", lambda e: do_signup())

root.mainloop()