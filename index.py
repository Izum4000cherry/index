#!/usr/bin/env python3
import random
import string
import time

try:
    import tkinter as tk
    TK_AVAILABLE = True
except Exception:
    tk = None
    TK_AVAILABLE = False


class RevealTypingApp:
    def __init__(self, root):
        self.root = root
        root.title("Постепенное появление текста")

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(padx=10, pady=10)
        self.entry.insert(0, "Напишите слово и нажмите Enter")
        self.entry.bind('<Return>', self.start)

        self.canvas = tk.Canvas(root, height=60, bg='white')
        self.canvas.pack(fill='x', padx=10, pady=10)

        self.text_id = None
        self.target = ""
        self.revealed = 0
        self.running = False

        self.chars = string.ascii_letters + string.digits + string.punctuation

    def start(self, event=None):
        self.target = self.entry.get()
        self.revealed = 0
        self.running = True
        if self.text_id:
            self.canvas.delete(self.text_id)
        self.text_id = self.canvas.create_text(10, 30, anchor='w', font=('Helvetica', 32), fill='#00bfff')
        self.animate()

    def animate(self):
        if not self.running:
            return
        # build display: revealed letters + changing placeholders
        display = ''
        for i, ch in enumerate(self.target):
            if i < self.revealed:
                display += ch
            else:
                display += random.choice(self.chars)

        # update canvas text
        self.canvas.itemconfigure(self.text_id, text=display)

        # sometimes reveal next letter
        # adjust speed: smaller delay -> faster
        if self.revealed < len(self.target):
            # reveal next letter occasionally
            if random.random() < 0.25:
                self.revealed += 1
            self.root.after(80, self.animate)
        else:
            # fully revealed, stop changing
            self.running = False


if __name__ == '__main__':
    if TK_AVAILABLE:
        root = tk.Tk()
        app = RevealTypingApp(root)
        root.mainloop()
    else:
        # Fallback console mode when tkinter isn't available
        # The target text is set in the code below (no terminal input)
        # Set the text to reveal here (edit in code, not prompted in terminal):
        target = '_Clear._'
        revealed = 0
        chars = string.ascii_letters + string.digits + string.punctuation
        running = True
        while running:
            display = ''
            for i, ch in enumerate(target):
                if i < revealed:
                    display += ch
                else:
                    display += random.choice(chars)
            print('\r' + display, end='', flush=True)
            if revealed < len(target):
                if random.random() < 0.25:
                    revealed += 1
                time.sleep(0.08)
            else:
                running = False
        print()
        # exiting without waiting for Enter
