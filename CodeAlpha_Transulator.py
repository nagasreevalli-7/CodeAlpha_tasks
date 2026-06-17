from tkinter import *
from deep_translator import GoogleTranslator

def translate_text():
    text = entry.get()
    translated = GoogleTranslator(source='auto', target=lang.get()).translate(text)
    result.config(text=translated)

root = Tk()
root.title("🌸 Pastel Translator")
root.geometry("400x300")
root.configure(bg="#f8e8ff")  # light lavender background

# Title
title = Label(root, text="Pastel Translator",
              font=("Arial", 16, "bold"),
              fg="#5a5a5a", bg="#f8e8ff")
title.pack(pady=10)

# Input box
entry = Entry(root, width=40, font=("Arial", 12),
              bg="#ffffff", fg="#5a5a5a", insertbackground="#5a5a5a")
entry.pack(pady=10)

# Language selection
lang = StringVar(value="te")
dropdown = OptionMenu(root, lang, "te", "hi", "en", "fr")
dropdown.config(bg="#e0bbff", fg="#5a5a5a",
                activebackground="#d1a3ff")
dropdown["menu"].config(bg="#ffffff", fg="#5a5a5a")
dropdown.pack(pady=10)

# Button
btn = Button(root, text="Translate",
             command=translate_text,
             bg="#d1a3ff", fg="white",
             font=("Arial", 10, "bold"),
             activebackground="#b980ff",
             width=15)
btn.pack(pady=10)

# Output
result = Label(root, text="", wraplength=350,
               font=("Arial", 12),
               fg="#5a5a5a", bg="#f8e8ff")
result.pack(pady=10)

root.mainloop()