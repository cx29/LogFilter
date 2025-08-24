import tkinter as tk
from tkinter import filedialog


def select_file():
    filename = filedialog.askopenfilename(
        title="Select File",
        filetypes=(("Text Files", "*.log *.txt"), ("All Files", "*.*")),
    )
    return filename
