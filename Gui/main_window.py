import tkinter as tk
from Gui.file_dialog import select_file
from Gui.Components.log_button import LogButton
from core.log_reader import read_log_file


class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Log Filter")
        self.root.geometry("800x600")

        self.select_btn = tk.Button(
            self.root,
            text="select file",
            command=self.load_log_file
        )
        self.select_btn.pack(pady=10)
        self.log_frame = tk.Frame(self.root)
        self.log_frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self.log_frame)
        self.scrollbar = tk.Scrollbar(self.log_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        self.canvas.bind_all("<Button-4>", self.on_mousewheel)
        self.canvas.bind_all("<Button-5>", self.on_mousewheel)

    def load_log_file(self):
        filePath = select_file()
        if not filePath:
            return

        logs = read_log_file(filePath)
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        for i, line in enumerate(logs):
            btn = LogButton(
                self.scrollable_frame,
                text=line,
                width=100,
                relief="groove"
            )
            btn.pack(fill="x", padx=5, pady=2)

    def on_mousewheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")
        else:
            direction = -1 if event.delta > 0 else 1
            self.canvas.yview_scroll(direction, "units")

    def run(self):
        self.root.mainloop()
