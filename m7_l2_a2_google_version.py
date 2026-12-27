from tkinter import *

# Color Palette
BG_MAIN = "#F8FAFC"       # Soft Slate White (Window & Label Background)
TEXT_PRIMARY = "#0F172A"  # Deep Slate (Labels & Input Text)
INPUT_BG = "#FFFFFF"      # Pure White (Entry & Text Box Background)
ACCENT_BG = "#2563EB"     # Vibrant Royal Blue (Button)
ACCENT_HOVER = "#1D4ED8"  # Darker Blue (Button Active State)
ACCENT_TEXT = "#FFFFFF"   # Crisp White (Button Text)
SUCCESS_BG = "#F1F5F9"    # Subtle Cool Gray (Output Box)

window = Tk()
window.title("Create Account")
window.geometry("400x320")
window.configure(bg=BG_MAIN)

frame = Frame(master=window, height=320, width=400, bg=BG_MAIN)

# Labels blend seamlessly into the background
lbl1 = Label(master=frame, text="Enter your name:", font=("Arial", 10, "bold"), fg=TEXT_PRIMARY, bg=BG_MAIN)
lbl2 = Label(master=frame, text="Enter your email:", font=("Arial", 10, "bold"), fg=TEXT_PRIMARY, bg=BG_MAIN)
lbl3 = Label(master=frame, text="Enter your password:", font=("Arial", 10, "bold"), fg=TEXT_PRIMARY, bg=BG_MAIN)

# Styled Entry fields
name_entry = Entry(frame, width=28, bg=INPUT_BG, fg=TEXT_PRIMARY, relief="solid", bd=1)
email_entry = Entry(frame, width=28, bg=INPUT_BG, fg=TEXT_PRIMARY, relief="solid", bd=1)
password_entry = Entry(frame, width=28, show="*", bg=INPUT_BG, fg=TEXT_PRIMARY, relief="solid", bd=1)

# Sized Text box so it doesn't overflow the 400x320 window
text_box = Text(master=frame, height=4, width=45, font=("Arial", 10), fg="#15803D", bg=SUCCESS_BG, relief="solid", bd=1)

def display():
    name = name_entry.get().strip()
    text_box.delete("1.0", END)  # Clears previous message before showing the new one
    if name:
        message = f"Hey {name}!\nYou have successfully created an account!"
    else:
        message = "Hey!\nYou have successfully created an account!"
    text_box.insert(END, message)

# High-contrast primary action button
btn = Button(
    master=frame,
    text="Create Account",
    command=display,
    font=("Arial", 10, "bold"),
    fg=ACCENT_TEXT,
    bg=ACCENT_BG,
    activebackground=ACCENT_HOVER,
    activeforeground=ACCENT_TEXT,
    relief="flat",
    padx=12,
    pady=4,
    cursor="hand2"
)

# Layout
frame.place(x=0, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=175, y=20)

lbl2.place(x=20, y=60)
email_entry.place(x=175, y=60)

lbl3.place(x=20, y=100)
password_entry.place(x=175, y=100)

btn.place(x=175, y=140)
text_box.place(x=20, y=195)

window.mainloop()
