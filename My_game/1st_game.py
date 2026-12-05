import tkinter as tk
import random

WIDTH, HEIGHT = 700, 520
START_BUDGET = 100000
START_APPROVAL = 50

COLORS = {
    "bg": "#1b2a41",
    "panel": "#324a5f",
    "card": "#f4f1de",
    "text": "#ffffff",
    "dark": "#1b1b2f",
    "gold": "#f2cc8f",
    "money": "#2ecc71",
    "approval": "#3498db",
    "bad": "#e74c3c",
    "button": "#16a085",
}

# Each choice is a tuple: (text, budget change, approval change)
EVENTS = [
    {"problem": "A flood damaged the main road!",
     "choices": [("Repair it fully", -30000, 15),
                 ("Patch it cheaply", -8000, 3),
                 ("Ignore it", 0, -15)]},
    {"problem": "The barangay fiesta is coming up.",
     "choices": [("Big celebration", -25000, 12),
                 ("Simple program", -7000, 4),
                 ("Cancel it", 0, -10)]},
    {"problem": "A brownout hit the whole purok for two days.",
     "choices": [("Buy a generator", -20000, 10),
                 ("Coordinate with the electric coop", -3000, 5),
                 ("Tell residents to wait", 0, -12)]},
    {"problem": "Stray dogs are scaring the kids on the way to school.",
     "choices": [("Run an anti-rabies and impound drive", -10000, 9),
                 ("Post warning signs only", -1000, 1),
                 ("Do nothing", 0, -8)]},
    {"problem": "Youth want a new basketball court.",
     "choices": [("Build a covered court", -35000, 16),
                 ("Repaint the old court", -5000, 5),
                 ("Say there is no budget", 0, -9)]},
    {"problem": "A typhoon is coming. Families need evacuation help.",
     "choices": [("Prepare relief packs and a shelter", -22000, 14),
                 ("Only send text alerts", -1500, 2),
                 ("Hope it misses us", 0, -18)]},
    {"problem": "Garbage is piling up in the market area.",
     "choices": [("Hire extra collectors", -12000, 8),
                 ("Start a clean-up volunteer day", -2000, 6),
                 ("Ignore the smell", 0, -10)]},
    {"problem": "Mothers ask for a feeding program for malnourished kids.",
     "choices": [("Fund a 3-month program", -18000, 13),
                 ("One-time feeding day", -4000, 4),
                 ("Decline the request", 0, -11)]},
]

TOTAL_MONTHS = len(EVENTS)   # add more events to make the game longer!


class BarangayGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Barangay Captain Simulator")
        self.root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg=COLORS["bg"], highlightthickness=0)
        self.canvas.pack()

        self.budget = START_BUDGET
        self.approval = START_APPROVAL
        self.month = 1
        self.deck = []
        self.feedback = ""
        self.show_welcome()

    # ---------------- UI helpers ----------------
    def draw_button(self, cx, cy, w, h, text, command, tag, size=13):
        x1, y1, x2, y2 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["button"],
                                     outline="white", width=2, tags=tag)
        self.canvas.create_text(cx, cy, text=text, fill="white",
                                font=("Arial", size, "bold"), tags=tag)
        self.canvas.tag_bind(tag, "<Button-1>", lambda e: command())

    def draw_meter(self, x, y, w, label, value, maximum, color):
        ratio = max(0, min(1, value / maximum))
        self.canvas.create_text(x, y - 14, anchor="w", text=label,
                                fill=COLORS["text"], font=("Arial", 11, "bold"))
        self.canvas.create_rectangle(x, y, x + w, y + 22, fill=COLORS["dark"],
                                     outline="white")
        if ratio > 0:
            self.canvas.create_rectangle(x, y, x + w * ratio, y + 22,
                                         fill=color, outline="")

    def draw_hall(self, x, y):
        """A little barangay hall made from shapes."""
        c = self.canvas
        c.create_polygon(x - 10, y + 30, x + 60, y, x + 130, y + 30,
                         fill="#c0392b", outline="black", width=2)       # roof
        c.create_rectangle(x, y + 30, x + 120, y + 90, fill=COLORS["gold"],
                           outline="black", width=2)                      # walls
        c.create_rectangle(x + 50, y + 52, x + 70, y + 90, fill="#6d4c41",
                           outline="black")                               # door
        c.create_rectangle(x + 12, y + 45, x + 35, y + 65, fill="#85c1e9",
                           outline="black")                               # windows
        c.create_rectangle(x + 85, y + 45, x + 108, y + 65, fill="#85c1e9",
                           outline="black")
        c.create_line(x + 60, y, x + 60, y - 22, fill="black", width=2)  # flag pole
        c.create_polygon(x + 60, y - 22, x + 80, y - 16, x + 60, y - 10,
                         fill="#f1c40f", outline="black")
        c.create_text(x + 60, y + 105, text="BARANGAY HALL",
                      fill=COLORS["text"], font=("Arial", 9, "bold"))

    # ---------------- screens ----------------
    def show_welcome(self):
        self.canvas.delete("all")
        cx = WIDTH // 2
        self.draw_hall(cx - 60, 90)
        self.canvas.create_text(cx, 250, text="BARANGAY CAPTAIN",
                                fill=COLORS["gold"], font=("Arial", 34, "bold"))
        self.canvas.create_text(cx, 295, text="SIMULATOR",
                                fill=COLORS["text"], font=("Arial", 26, "bold"))
        self.canvas.create_text(cx, 340,
                                text="Manage the budget. Keep the people happy. Get re-elected!",
                                fill="#bdc3c7", font=("Arial", 12, "italic"))
        self.draw_button(cx, 410, 200, 46, "START", self.start_game, "btn_start", 15)

    def start_game(self):
        self.budget = START_BUDGET
        self.approval = START_APPROVAL
        self.month = 1
        self.deck = EVENTS[:]
        random.shuffle(self.deck)
        self.feedback = "Welcome, Kap! Make your first decision."
        self.draw_turn()

    def draw_turn(self):
        c = self.canvas
        c.delete("all")
        event = self.deck[self.month - 1]

        # top bar
        c.create_rectangle(0, 0, WIDTH, 50, fill=COLORS["dark"], outline="")
        c.create_text(20, 25, anchor="w", text=f"Month {self.month} / {TOTAL_MONTHS}",
                      fill=COLORS["gold"], font=("Arial", 16, "bold"))
        c.create_text(WIDTH - 20, 25, anchor="e", text="Kap's Desk",
                      fill=COLORS["text"], font=("Arial", 14, "bold"))

        # meters + hall
        self.draw_meter(30, 90, 380, f"BUDGET: P{max(0, self.budget):,}",
                        self.budget, START_BUDGET, COLORS["money"])
        self.draw_meter(30, 145, 380, f"APPROVAL: {self.approval}%",
                        self.approval, 100, COLORS["approval"])
        self.draw_hall(520, 60)

        # event card
        c.create_rectangle(30, 190, WIDTH - 30, 265, fill=COLORS["card"],
                           outline=COLORS["gold"], width=3)
        c.create_text(WIDTH // 2, 227, text=event["problem"], fill=COLORS["dark"],
                      font=("Arial", 15, "bold"), width=WIDTH - 90, justify="center")

        # choice buttons
        for i, (text, money, appr) in enumerate(event["choices"]):
            self.draw_button(WIDTH // 2, 315 + i * 55, 600, 44, f"{i + 1}. {text}",
                             lambda idx=i: self.choose(idx), f"choice_{i}")

        c.create_text(WIDTH // 2, 495, text=self.feedback, fill="#bdc3c7",
                      font=("Arial", 10, "italic"), width=WIDTH - 40)

    # ---------------- game logic ----------------
    def choose(self, index):
        event = self.deck[self.month - 1]
        text, money, appr = event["choices"][index]
        self.budget += money
        self.approval = max(0, min(100, self.approval + appr))
        self.feedback = f"You chose: {text}  ({money:+,} budget, {appr:+} approval)"

        if self.budget <= 0:
            self.show_ending("BANKRUPT!", "The barangay ran out of funds.", COLORS["bad"])
        elif self.approval <= 0:
            self.show_ending("VOTED OUT!", "The residents lost trust in you.", COLORS["bad"])
        elif self.month >= TOTAL_MONTHS:
            if self.approval >= 75:
                self.show_ending("BARANGAY HERO!", "Everyone wants you for another term!", COLORS["money"])
            elif self.approval >= 40:
                self.show_ending("RE-ELECTED!", "You won another term, Kap!", COLORS["gold"])
            else:
                self.show_ending("NARROW LOSS", "The people wanted better.", COLORS["bad"])
        else:
            self.month += 1
            self.draw_turn()

    def show_ending(self, title, subtitle, color):
        c = self.canvas
        c.delete("all")
        cx = WIDTH // 2
        c.create_text(cx, 120, text=title, fill=color, font=("Arial", 40, "bold"))
        c.create_text(cx, 180, text=subtitle, fill="white", font=("Arial", 15))
        c.create_text(cx, 250, text=f"Final Budget: P{max(0, self.budget):,}",
                      fill=COLORS["money"], font=("Arial", 18, "bold"))
        c.create_text(cx, 290, text=f"Final Approval: {self.approval}%",
                      fill=COLORS["approval"], font=("Arial", 18, "bold"))
        self.draw_button(cx, 370, 220, 46, "PLAY AGAIN", self.start_game, "btn_again")
        self.draw_button(cx, 430, 220, 46, "MAIN MENU", self.show_welcome, "btn_menu")


def main():
    root = tk.Tk()
    BarangayGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()