import tkinter as tk


class LogButton(tk.Button):
    def __init__(self, parent, text, *args, **kwargs):
        super().__init__(parent,
                         text=text,
                         anchor="w",
                         wraplength=600,
                         *args,
                         **kwargs
                         )
        self.log_text = text
