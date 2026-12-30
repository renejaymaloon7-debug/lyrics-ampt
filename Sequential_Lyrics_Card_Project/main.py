import tkinter as tk

# Sequential lyric-card desktop animation.
# Each line appears on a white card, then the next line replaces it.
# SPACE = pause/resume | R = restart | ESC = close

LYRICS = [
    "Ang ibig kong sabihin ay (Ooh)",
    "Hindi ko kaya nang wala ka (Ooh)",
    "Nahihirapang makalaya (Ooh)",
    "Papa'no pa makakaalis (Ooh)",
    "Kung araw-araw ka na lang nami-miss? (Ooh)",
    "Malaala mo'y nandito pa rin (Ooh)",
    "Kahit na ika'y umalis",
    "[Bridge]",
    "Kahit na ika'y umalis",
    "Lagi ka, lagi ka pa ring nami-miss",
    "Kahit na, kahit na ika'y umalis",
    "Lagi ka, lagi ka pa ring nami-miss",
    "Kahit na, kahit na ika'y umalis (Ah)",
    "Lagi ka, lagi ka pa ring nami-miss (Ah)",
    "Kahit na, kahit na ika'y umalis",
    "Lagi ka, lagi ka pa ring nami-miss",


]

BG = "#050505"
CARD = "#eeeeee"
INK = "#171717"
MUTED = "#777777"

class SequentialLyrics:
    def __init__(self, root):
        self.root = root
        root.title("Sequential Lyrics")
        root.geometry("900x560")
        root.configure(bg=BG)
        root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=900, height=560,
                                bg=BG, highlightthickness=0)
        self.canvas.pack()

        self.canvas.create_text(
            450, 42, text="LYRICS",
            fill="#bbbbbb", font=("Arial", 12, "bold")
        )

        # White lyric card inspired by the supplied reference image.
        self.card = self.canvas.create_rectangle(
            180, 135, 720, 425, fill=CARD, outline=CARD
        )
        self.lyric = self.canvas.create_text(
            450, 280, text="", fill=INK,
            font=("Arial", 25, "bold"),
            width=475, justify="center"
        )

        self.counter = self.canvas.create_text(
            450, 465, text="", fill=MUTED,
            font=("Arial", 10)
        )
        self.help = self.canvas.create_text(
            450, 515,
            text="SPACE  Pause / Resume     R  Restart     ESC  Exit",
            fill="#888888", font=("Arial", 10)
        )

        self.index = 0
        self.paused = False
        self.after_id = None

        root.bind("<space>", self.toggle_pause)
        root.bind("r", self.restart)
        root.bind("R", self.restart)
        root.bind("<Escape>", lambda event: root.destroy())

        self.show_line()

    def show_line(self):
        if self.paused:
            return

        if self.index >= len(LYRICS):
            self.canvas.itemconfig(self.lyric, text="Salamat sa pakikinig.")
            self.canvas.itemconfig(self.counter, text="END")
            return

        line = LYRICS[self.index]
        self.canvas.itemconfig(self.lyric, text=line)
        self.canvas.itemconfig(
            self.counter,
            text=f"{self.index + 1} / {len(LYRICS)}"
        )
        self.index += 1
        self.after_id = self.root.after(2500, self.show_line)

    def toggle_pause(self, event=None):
        self.paused = not self.paused
        if self.paused:
            if self.after_id is not None:
                self.root.after_cancel(self.after_id)
            self.canvas.itemconfig(self.counter, text="PAUSED")
        else:
            self.show_line()

    def restart(self, event=None):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
        self.index = 0
        self.paused = False
        self.show_line()


if __name__ == "__main__":
    root = tk.Tk()
    SequentialLyrics(root)
    root.mainloop()
