from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip

# Translate Function
def translate_text():
    try:
        text = input_text.get("1.0", END).strip()

        if not text:
            messagebox.showwarning(
                "Warning",
                "Please enter some text."
            )
            return

        source = source_lang.get()
        target = target_lang.get()

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )

# Copy Function
def copy_text():
    text = output_text.get("1.0", END).strip()

    if text:
        pyperclip.copy(text)
        messagebox.showinfo(
            "Copied",
            "Translated text copied!"
        )

# Main Window
root = Tk()
root.title("Language Translator")
root.geometry("700x500")
root.resizable(False, False)

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko"
}

# Title
Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 18, "bold")
).pack(pady=10)

# Input Text
Label(
    root,
    text="Enter Text"
).pack()

input_text = Text(
    root,
    height=6,
    width=70
)
input_text.pack(pady=5)

# Language Selection
frame = Frame(root)
frame.pack(pady=10)

source_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)

source_lang.set("English")
source_lang.grid(row=0, column=0, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)

target_lang.set("Hindi")
target_lang.grid(row=0, column=1, padx=10)

# Translate Button
Button(
    root,
    text="Translate",
    font=("Arial", 12),
    command=lambda: translate_api()
).pack(pady=10)

# Output Text
Label(
    root,
    text="Translated Text"
).pack()

output_text = Text(
    root,
    height=6,
    width=70
)

output_text.pack(pady=5)

# Copy Button
Button(
    root,
    text="Copy Translation",
    command=copy_text
).pack(pady=10)

# Translation API Wrapper
def translate_api():
    source_code = languages[source_lang.get()]
    target_code = languages[target_lang.get()]

    try:
        text = input_text.get("1.0", END).strip()

        if text == "":
            messagebox.showwarning(
                "Warning",
                "Enter text first"
            )
            return

        translated = GoogleTranslator(
            source=source_code,
            target=target_code
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )

root.mainloop()