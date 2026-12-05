import tkinter as tk
import random
import math

WIDTH, HEIGHT = 700, 500
TOP = 50                      # height of the HUD bar
PLAYER_SPEED = 4
DOG_WALK_SPEED = 1.8
DOG_CHASE_SPEED = 2.8
CHASE_RANGE = 170
GAME_SECONDS = 60
FPS_DELAY = 16                # ms between frames (about 60 frames per second)

MOVE_KEYS = {
    "Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
    "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0),
}


class RunGame:
    def __init__(self, root):
        root.title("Plaza Run")
        root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg="#4caf50", highlightthickness=0)
        self.canvas.pack()
        self.keys = set()                       # keys being held down right now
        root.bind("<KeyPress>", self.key_down)
        root.bind("<KeyRelease>", self.key_up)
        self.reset()
        self.loop()

    def reset(self):
        self.px, self.py = WIDTH / 2, HEIGHT / 2
        self.score = 0
        self.lives = 3
        self.time_left = float(GAME_SECONDS)
        self.invincible = 0.0
        self.over = False
        self.coins = [self.new_coin() for _ in range(5)]
        self.dogs = []
        for _ in range(3):
            self.dogs.append({
                "x": random.choice([60, WIDTH - 60]),
                "y": random.choice([TOP + 60, HEIGHT - 60]),
                "angle": random.uniform(0, 2 * math.pi),
                "timer": 0,
            })

    def new_coin(self):
        return [random.randint(30, WIDTH - 30), random.randint(TOP + 30, HEIGHT - 30)]

    # ---------------- input ----------------
    def key_down(self, event):
        self.keys.add(event.keysym)
        if event.keysym in ("r", "R"):
            self.reset()

    def key_up(self, event):
        self.keys.discard(event.keysym)

    # ---------------- game loop ----------------
    def loop(self):
        self.update()
        self.draw()
        self.canvas.after(FPS_DELAY, self.loop)     # call loop() again, forever

    def update(self):
        if self.over:
            return
        dt = FPS_DELAY / 1000
        self.time_left -= dt
        self.invincible = max(0, self.invincible - dt)

        # move the player
        for key in self.keys:
            if key in MOVE_KEYS:
                dx, dy = MOVE_KEYS[key]
                self.px += dx * PLAYER_SPEED
                self.py += dy * PLAYER_SPEED
        self.px = max(18, min(WIDTH - 18, self.px))
        self.py = max(TOP + 18, min(HEIGHT - 18, self.py))

        # collect coins
        for coin in self.coins[:]:
            if math.hypot(coin[0] - self.px, coin[1] - self.py) < 24:
                self.coins.remove(coin)
                self.coins.append(self.new_coin())
                self.score += 10

        # move the dogs
        for dog in self.dogs:
            dist = math.hypot(self.px - dog["x"], self.py - dog["y"])
            if dist < CHASE_RANGE:                  # chase!
                angle = math.atan2(self.py - dog["y"], self.px - dog["x"])
                speed = DOG_CHASE_SPEED
            else:                                   # wander
                dog["timer"] -= 1
                if dog["timer"] <= 0:
                    dog["angle"] = random.uniform(0, 2 * math.pi)
                    dog["timer"] = random.randint(30, 90)
                angle = dog["angle"]
                speed = DOG_WALK_SPEED
            dog["x"] += math.cos(angle) * speed
            dog["y"] += math.sin(angle) * speed
            dog["x"] = max(20, min(WIDTH - 20, dog["x"]))
            dog["y"] = max(TOP + 20, min(HEIGHT - 20, dog["y"]))

            # dog bites the player
            if dist < 28 and self.invincible <= 0:
                self.lives -= 1
                self.invincible = 1.5
                self.px, self.py = WIDTH / 2, HEIGHT / 2

        if self.lives <= 0 or self.time_left <= 0:
            self.over = True

    # ---------------- drawing ----------------
    def draw(self):
        c = self.canvas
        c.delete("all")

        # path and decorations
        c.create_rectangle(0, 230, WIDTH, 290, fill="#d7ccc8", outline="")
        c.create_oval(560, 80, 660, 150, fill="#4fc3f7", outline="#0288d1", width=3)

        # HUD
        c.create_rectangle(0, 0, WIDTH, TOP, fill="#1b2a41", outline="")
        c.create_text(15, 25, anchor="w", fill="#f2cc8f", font=("Arial", 14, "bold"),
                      text=f"Score: {self.score}")
        c.create_text(WIDTH // 2, 25, fill="white", font=("Arial", 14, "bold"),
                      text=f"Time: {int(self.time_left)}")
        c.create_text(WIDTH - 15, 25, anchor="e", fill="#e74c3c",
                      font=("Arial", 16, "bold"), text="\u2665 " * self.lives)

        # coins
        for x, y in self.coins:
            c.create_oval(x - 10, y - 10, x + 10, y + 10, fill="#f9d423",
                          outline="#b9770e", width=2)
            c.create_text(x, y, text="P", fill="#7d5a00", font=("Arial", 9, "bold"))

        # dogs
        for dog in self.dogs:
            x, y = dog["x"], dog["y"]
            c.create_oval(x - 14, y - 10, x + 14, y + 12, fill="#8d6e63", outline="black")
            c.create_oval(x - 16, y - 16, x - 6, y - 4, fill="#5d4037", outline="black")
            c.create_oval(x + 6, y - 16, x + 16, y - 4, fill="#5d4037", outline="black")
            c.create_oval(x - 6, y - 3, x - 2, y + 1, fill="black")
            c.create_oval(x + 2, y - 3, x + 6, y + 1, fill="black")

        # player (blinks while protected)
        if self.invincible <= 0 or int(self.invincible * 10) % 2 == 0:
            x, y = self.px, self.py
            c.create_rectangle(x - 9, y, x + 9, y + 18, fill="#e91e63", outline="black")
            c.create_oval(x - 11, y - 18, x + 11, y + 4, fill="#f5cba7", outline="black", width=2)
            c.create_oval(x - 5, y - 10, x - 2, y - 7, fill="black")
            c.create_oval(x + 2, y - 10, x + 5, y - 7, fill="black")

        if self.over:
            c.create_rectangle(150, 160, 550, 340, fill="black", outline="white", width=3)
            c.create_text(WIDTH // 2, 210, text="TIME'S UP!" if self.lives > 0 else "CAUGHT!",
                          fill="#f2cc8f", font=("Arial", 30, "bold"))
            c.create_text(WIDTH // 2, 265, text=f"Final Score: {self.score}",
                          fill="white", font=("Arial", 18))
            c.create_text(WIDTH // 2, 305, text="Press R to play again",
                          fill="#bdc3c7", font=("Arial", 13, "italic"))


def main():
    root = tk.Tk()
    RunGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()