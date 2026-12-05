"""
RUN BOI
A Tkinter maze game: you are a MOUSE trapped in a maze. Two hungry CATS chase you!
Grab the key, collect cheese, find the hammer, and escape through the door.
At the door you must answer a BUGTONG (riddle) with A / B / C - while the cats keep running!

Python concepts used:
  - Variables and data types (int, str, bool, float, list, tuple, dict)
  - Operators (arithmetic, comparison, logical, assignment)
  - Conditional statements (if / elif / else)
  - Loops (for loops, timers using after())
  - Lists and tuples
  - Functions (and a class to organize the game)
"""

import tkinter as tk
import random

# ----------------------------------------------------------------------
# CONSTANTS (variables with different data types)
# ----------------------------------------------------------------------
CELL = 40                   # int   - size of one tile in pixels
HUD_HEIGHT = 50             # int   - height of the top information bar
BAR_HEIGHT = 110            # int   - height of the bottom bar (hint / bugtong)
TIME_PER_LEVEL = 90         # int   - seconds given for each level
START_LIVES = 3             # int   - number of lives
CAT_SPEED_MS = (420, 360, 300)       # tuple - cat move delay per level (smaller = faster)
CHASE_CHANCE = (0.80, 0.85, 0.90)    # tuple - chance a cat chases instead of wandering
ANGRY_SPEED_FACTOR = 0.6    # float - an ANGRY cat waits only 60% of the normal delay
CAT_HEAD_START_MS = 800     # int   - cats wait a moment after "GO!"
RESPAWN_SECONDS = 3         # int   - seconds before the mouse comes back after a hit
SHIELD_MS = 2000            # int   - protection time after respawning
COUNTDOWN_STEP_MS = 800     # int   - time for each READY / SET / GO step
WEAPON_RANGE = 2            # int   - how many tiles away the hammer can hit
KILL_POINTS = 100           # int   - points for knocking out a cat
GAME_TITLE = "RUN BOI"      # str
DEFAULT_HINT = "Find the key, then go to the door and answer the BUGTONG!"

COLORS = {
    "bg": "#1b1b2f",
    "wall": "#3d3d6b",
    "floor": "#e8e2d0",
    "player": "#9b9b9b",
    "guard": "#e67e22",
    "angry": "#c0392b",
    "danger": "#e74c3c",
    "cheese": "#f9d423",
    "key": "#f1c40f",
    "weapon": "#95a5a6",
    "shield": "#00e5ff",
    "door_locked": "#8e44ad",
    "door_open": "#2ecc71",
    "text": "#ffffff",
    "button": "#16a085",
}

# Key name -> (dx, dy) as tuples
DIRECTIONS = {
    "Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
    "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0),
    "W": (0, -1), "S": (0, 1), "A": (-1, 0), "D": (1, 0),
}
CAT_MOVES = [(0, -1), (0, 1), (-1, 0), (1, 0)]   # list of tuples
ANSWER_KEYS = {"a": 0, "b": 1, "c": 2, "1": 0, "2": 1, "3": 2}

# ----------------------------------------------------------------------
# BUGTONG (RIDDLES) - list of tuples: (riddle, correct answer, wrong choices)
# Add your own! Each riddle needs at least 2 wrong choices.
# ----------------------------------------------------------------------
RIDDLES = [
    ("Ano ang tawag sa palaka na di tumatalon?", "Palakad",
     ["Palakpak", "Palakasin", "Palatandaan"]),
    ("Isang balong malalim, puno ng patalim.", "Bibig",
     ["Balon", "Kamay", "Bundok"]),
    ("Hindi hayop, hindi tao, may ngipin ngunit hindi nangangagat.", "Suklay",
     ["Payong", "Sombrero", "Unan"]),
    ("Nakaupo na ang reyna, nakasuot ng sandamakmak na saya.", "Sibuyas",
     ["Kamatis", "Saging", "Talong"]),
    ("Buto't balat, lumilipad.", "Saranggola",
     ["Bola", "Sapatos", "Tambol"]),
    ("Isang bayabas, pito ang butas.", "Mukha",
     ["Kamay", "Paa", "Tuhod"]),
    ("Pag-aari mo ngunit mas ginagamit ng ibang tao.", "Pangalan",
     ["Lapis", "Damit", "Sapatos"]),
]

# ----------------------------------------------------------------------
# LEVELS (a list of lists of strings)
#   # = wall   . = floor   P = player start   K = key
#   D = door   C = cheese   G = cat            W = hammer (weapon)
# ----------------------------------------------------------------------
LEVELS = [
    [   # Level 1
        "###############",
        "#P..#....G#...#",
        "#.#.#.###.#.#.#",
        "#.#...#...#.#.#",
        "#.#####.###.#.#",
        "#...C.#..W..#.#",
        "###.#.#.#####.#",
        "#K..#...#C....#",
        "#.#####.#.#####",
        "#......G#....D#",
        "###############",
    ],
    [   # Level 2
        "###############",
        "#P....#......G#",
        "#.###.#.#####.#",
        "#.#...#.#...#.#",
        "#.#.###.#.#.#.#",
        "#.#..W..#.#...#",
        "#.#######.###.#",
        "#...#C....#K..#",
        "###.#.#####.###",
        "#C..#...G.#..D#",
        "###############",
    ],
    [   # Level 3
        "###############",
        "#P..#.....#..K#",
        "#.#.#.###.#.###",
        "#.#...#C#...#C#",
        "#.#####.#.###.#",
        "#.....#.#...#.#",
        "#####.#.###.#.#",
        "#C.W..#...#...#",
        "#.#######.#.###",
        "#G..C...#.G..D#",
        "###############",
    ],
]


# ----------------------------------------------------------------------
# HELPER FUNCTIONS
# ----------------------------------------------------------------------
def calculate_bonus(time_left, lives):
    """Return the bonus points earned when finishing a level."""
    time_bonus = time_left * 2          # arithmetic operator
    life_bonus = lives * 25
    return 100 + time_bonus + life_bonus


def find_next_step(grid, start, target):
    """Breadth-first search: return the next (x, y) tile a cat should step on
    to reach the mouse by the shortest path. Returns None if there is no path."""
    queue = [start]
    came_from = {start: None}
    while queue:
        current = queue.pop(0)
        if current == target:
            break
        for dx, dy in CAT_MOVES:
            nxt = (current[0] + dx, current[1] + dy)
            if nxt in came_from or grid[nxt[1]][nxt[0]] in ("#", "D"):
                continue
            came_from[nxt] = current
            queue.append(nxt)
    if target not in came_from or target == start:
        return None
    step = target
    while came_from[step] != start:      # walk back to the first step
        step = came_from[step]
    return step


def format_time(seconds):
    """Turn seconds into M:SS text."""
    minutes = seconds // 60             # floor division
    secs = seconds % 60                 # modulus
    return f"{minutes}:{secs:02d}"


# ----------------------------------------------------------------------
# MAIN GAME CLASS
# ----------------------------------------------------------------------
class MazeGame:
    def __init__(self, root):
        self.root = root
        self.root.title(GAME_TITLE)
        self.root.resizable(False, False)

        self.cols = len(LEVELS[0][0])
        self.rows = len(LEVELS[0])
        self.width = self.cols * CELL
        self.maze_height = self.rows * CELL
        self.height = HUD_HEIGHT + self.maze_height + BAR_HEIGHT

        self.canvas = tk.Canvas(root, width=self.width, height=self.height,
                                bg=COLORS["bg"], highlightthickness=0)
        self.canvas.pack()

        # Game variables
        self.state = "welcome"   # welcome / instructions / countdown / playing / riddle / between / over
        self.level_index = 0
        self.score = 0
        self.lives = START_LIVES
        self.time_left = TIME_PER_LEVEL
        self.has_key = False
        self.has_weapon = False
        self.mouse_alive = True
        self.shielded = False
        self.respawn_left = 0
        self.message = ""
        self.hint = DEFAULT_HINT
        self.grid = []
        self.player = [1, 1]
        self.start_pos = (1, 1)
        self.guards = []                # list of dicts: {"pos": [x, y], "angry": bool, "after_id": id}
        self.riddle_question = ""
        self.correct_answer = ""
        self.choices = []
        self.level_start_score = 0
        self.won = False
        self.countdown_step_no = 0

        # ids of running timers
        self.timer_id = None
        self.respawn_id = None
        self.shield_id = None
        self.countdown_id = None

        self.root.bind("<Key>", self.on_key)
        self.show_welcome()

    # ------------------------------------------------------------------
    # UI helpers
    # ------------------------------------------------------------------
    def draw_button(self, cx, cy, w, h, text, command, tag=None, size=14):
        """Draw a clickable button on the canvas."""
        if tag is None:
            tag = "btn_" + text.replace(" ", "_").replace(".", "")   # no spaces in tags!
        x1, y1, x2, y2 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["button"],
                                     outline="white", width=2, tags=tag)
        self.canvas.create_text(cx, cy, text=text, fill="white",
                                font=("Arial", size, "bold"), tags=tag)
        self.canvas.tag_bind(tag, "<Button-1>", lambda e: command())

    def cancel_timer(self, name):
        """Cancel one named timer (timer_id, respawn_id, ...)."""
        after_id = getattr(self, name)
        if after_id is not None:
            self.root.after_cancel(after_id)
            setattr(self, name, None)

    def stop_timers(self):
        """Cancel every running timer so they do not stack up."""
        for name in ("timer_id", "respawn_id", "shield_id", "countdown_id"):
            self.cancel_timer(name)
        for cat in self.guards:
            if cat["after_id"] is not None:
                self.root.after_cancel(cat["after_id"])
                cat["after_id"] = None

    # ------------------------------------------------------------------
    # SCREENS
    # ------------------------------------------------------------------
    def show_welcome(self):
        self.stop_timers()
        self.state = "welcome"
        self.canvas.delete("all")
        cx = self.width // 2
        self.canvas.create_text(cx, 125, text="RUN BOI!",
                                fill=COLORS["key"], font=("Arial", 40, "bold"))
        self.canvas.create_text(cx, 185, text="Maze Escape",
                                fill=COLORS["text"], font=("Arial", 32, "bold"))
        self.canvas.create_text(cx, 245, text="You are the mouse. Dodge the cats. Escape the maze!",
                                fill="#bdc3c7", font=("Arial", 14, "italic"))
        self.canvas.create_rectangle(cx - 30, 285, cx + 30, 365,
                                     fill=COLORS["door_locked"], outline="white", width=3)
        self.canvas.create_oval(cx + 8, 320, cx + 20, 332, fill=COLORS["key"])
        self.draw_button(cx, 430, 180, 45, "START GAME", self.start_game)
        self.draw_button(cx, 490, 180, 45, "HOW TO PLAY", self.show_instructions)

    def show_instructions(self):
        self.state = "instructions"
        self.canvas.delete("all")
        cx = self.width // 2
        self.canvas.create_text(cx, 45, text="HOW TO PLAY",
                                fill=COLORS["key"], font=("Arial", 28, "bold"))
        lines = [
            "You are the MOUSE. 2 CATS are hunting you!",
            "GOAL: Grab the KEY, then reach the DOOR to escape.",
            "",
            "Move: Arrow Keys or W A S D",
            "Eat CHEESE for +10, grab the KEY for +50.",
            "Find the HAMMER, then press SPACE near a cat to KO it!",
            "The other cat gets ANGRY and runs faster!",
            "At the DOOR, pick the right answer (A / B / C) to the BUGTONG.",
            "The cats keep chasing while you choose - be quick!",
            "Wrong answer or a cat catches you = lose 1 life.",
            "After a hit, you respawn at the start in 3 seconds.",
            "Finish before the timer runs out!",
            "",
            "Clear all 3 levels to WIN.",
            "Press R any time to restart from Level 1.",
        ]
        y = 95
        for line in lines:               # loop through the instructions
            self.canvas.create_text(cx, y, text=line, fill=COLORS["text"],
                                    font=("Arial", 13))
            y += 27
        self.draw_button(cx, self.height - 40, 160, 42, "BACK", self.show_welcome)

    def show_level_complete(self, bonus):
        self.stop_timers()
        self.state = "between"
        self.draw_game()
        cx, cy = self.width // 2, self.height // 2
        self.canvas.create_rectangle(cx - 190, cy - 100, cx + 190, cy + 100,
                                     fill="#000000", outline=COLORS["door_open"], width=3)
        self.canvas.create_text(cx, cy - 55, text=f"LEVEL {self.level_index + 1} CLEAR!",
                                fill=COLORS["door_open"], font=("Arial", 24, "bold"))
        self.canvas.create_text(cx, cy - 15, text=f"Bonus: +{bonus}   Score: {self.score}",
                                fill="white", font=("Arial", 14))
        self.draw_button(cx, cy + 40, 170, 42, "NEXT LEVEL", self.next_level)

    def show_game_over(self, won, reason=""):
        self.stop_timers()
        self.state = "over"
        self.won = won
        self.canvas.delete("all")
        cx = self.width // 2
        if won:
            title, color = "MOUSE ESCAPED!", COLORS["door_open"]
            sub = "The little mouse escaped every maze!"
        else:
            title, color = "GAME OVER", COLORS["danger"]
            sub = reason
        self.canvas.create_text(cx, 120, text=title, fill=color,
                                font=("Arial", 42, "bold"))
        self.canvas.create_text(cx, 185, text=sub, fill="white", font=("Arial", 15))
        self.canvas.create_text(cx, 240, text=f"Final Score: {self.score}",
                                fill=COLORS["key"], font=("Arial", 26, "bold"))
        if won:
            self.draw_button(cx, 350, 220, 45, "PLAY AGAIN", self.start_game)
            self.draw_button(cx, 410, 220, 45, "MAIN MENU", self.show_welcome)
            hint = "Press ENTER to play again"
        else:
            self.draw_button(cx, 330, 220, 45, "TRY AGAIN", self.retry_level)
            self.draw_button(cx, 390, 220, 45, "PLAY AGAIN", self.start_game)
            self.draw_button(cx, 450, 220, 45, "MAIN MENU", self.show_welcome)
            hint = f"TRY AGAIN = Level {self.level_index + 1} again   |   PLAY AGAIN = from Level 1"
        self.canvas.create_text(cx, self.height - 30, text=hint, fill="#bdc3c7",
                                font=("Arial", 10))

    # ------------------------------------------------------------------
    # GAME FLOW
    # ------------------------------------------------------------------
    def start_game(self):
        """Reset everything and begin level 1."""
        self.score = 0
        self.lives = START_LIVES
        self.level_index = 0
        self.load_level()

    def retry_level(self):
        """Try the level where you lost again, with full lives."""
        self.score = self.level_start_score
        self.lives = START_LIVES
        self.load_level()

    def next_level(self):
        self.level_index += 1
        self.load_level()

    def load_level(self):
        """Read the level layout (list of strings) into a 2D list."""
        self.stop_timers()
        self.level_start_score = self.score
        layout = LEVELS[self.level_index]
        self.grid = []
        self.guards = []
        self.has_key = False
        self.has_weapon = False
        self.mouse_alive = True
        self.shielded = False
        self.time_left = TIME_PER_LEVEL
        self.message = ""
        self.hint = DEFAULT_HINT

        for r, row in enumerate(layout):          # loop over rows
            line = []
            for c, ch in enumerate(row):          # loop over columns
                if ch == "P":
                    self.player = [c, r]
                    self.start_pos = (c, r)
                    ch = "."
                elif ch == "G":
                    self.guards.append({"pos": [c, r], "angry": False, "after_id": None})
                    ch = "."
                line.append(ch)
            self.grid.append(line)

        self.countdown_step_no = 0
        self.state = "countdown"
        self.countdown_step()

    # ---------------- READY - SET - GO ----------------
    def countdown_step(self):
        """Show 1 READY / 2 SET / 3 GO before the level starts."""
        steps = [("1", "READY...", COLORS["danger"]),
                 ("2", "SET...", COLORS["key"]),
                 ("3", "GO!", COLORS["door_open"])]
        if self.state != "countdown":
            return
        if self.countdown_step_no >= len(steps):
            self.begin_play()
            return
        number, word, color = steps[self.countdown_step_no]
        self.countdown_step_no += 1
        self.draw_game()
        cx = self.width // 2
        cy = HUD_HEIGHT + self.maze_height // 2
        self.canvas.create_rectangle(cx - 140, cy - 100, cx + 140, cy + 100,
                                     fill="#000000", outline=color, width=4)
        self.canvas.create_text(cx, cy - 25, text=number, fill=color,
                                font=("Arial", 70, "bold"))
        self.canvas.create_text(cx, cy + 55, text=word, fill="white",
                                font=("Arial", 28, "bold"))
        self.countdown_id = self.root.after(COUNTDOWN_STEP_MS, self.countdown_step)

    def begin_play(self):
        """The countdown is over: start the timer and let the cats run."""
        self.state = "playing"
        self.message = "Find the key!"
        self.draw_game()
        self.timer_id = self.root.after(1000, self.tick)
        for cat in self.guards:
            cat["after_id"] = self.root.after(self.cat_delay(cat) + CAT_HEAD_START_MS,
                                              lambda c=cat: self.move_cat(c))

    # ---------------- timer ----------------
    def tick(self):
        """Countdown timer - runs once per second."""
        if self.state not in ("playing", "riddle"):
            return
        self.time_left -= 1
        if self.time_left <= 0:
            self.time_left = 0
            self.show_game_over(False, "Time's up! You never escaped the maze.")
            return
        self.draw_game()
        self.timer_id = self.root.after(1000, self.tick)

    # ---------------- cats ----------------
    def cat_delay(self, cat):
        """How long (ms) a cat waits between steps. Angry cats are faster."""
        delay = CAT_SPEED_MS[self.level_index]
        if cat["angry"]:
            delay = int(delay * ANGRY_SPEED_FACTOR)
        return delay

    def move_cat(self, cat):
        """One step for one cat: chase the mouse (shortest path) or wander."""
        if self.state not in ("playing", "riddle"):
            return
        if not any(c is cat for c in self.guards):      # this cat was knocked out
            return
        step = None
        chance = 1.0 if cat["angry"] else CHASE_CHANCE[self.level_index]
        if self.mouse_alive and random.random() < chance:
            step = find_next_step(self.grid, tuple(cat["pos"]), tuple(self.player))
        if step is None:                               # wander instead
            options = []
            for dx, dy in CAT_MOVES:
                nx, ny = cat["pos"][0] + dx, cat["pos"][1] + dy
                if self.grid[ny][nx] not in ("#", "D"):
                    options.append((nx, ny))
            if options:
                step = random.choice(options)
        if step is not None:
            cat["pos"] = [step[0], step[1]]
        self.check_guard_hit()
        if self.state in ("playing", "riddle"):
            self.draw_game()
            cat["after_id"] = self.root.after(self.cat_delay(cat),
                                              lambda c=cat: self.move_cat(c))

    def check_guard_hit(self):
        """A cat on the mouse's tile = lose a life, then respawn after 3 seconds."""
        if not self.mouse_alive or self.shielded:
            return
        for cat in self.guards:
            if cat["pos"] == self.player:
                self.lives -= 1
                if self.lives <= 0:
                    self.show_game_over(False, "The cats caught you!")
                else:
                    self.start_respawn()
                return

    # ---------------- respawn ----------------
    def start_respawn(self):
        self.mouse_alive = False
        self.state = "playing"            # closes the riddle if it was open
        self.respawn_left = RESPAWN_SECONDS
        self.respawn_tick()

    def respawn_tick(self):
        """Counts 3... 2... 1... then puts the mouse back at the start."""
        if self.state not in ("playing", "riddle"):
            return
        if self.respawn_left > 0:
            self.message = f"A cat got you! Respawning in {self.respawn_left}..."
            self.respawn_left -= 1
            self.draw_game()
            self.respawn_id = self.root.after(1000, self.respawn_tick)
        else:
            self.player = list(self.start_pos)
            self.mouse_alive = True
            self.shielded = True
            self.message = "Back in the maze! Shield ON for 2 seconds."
            self.draw_game()
            self.shield_id = self.root.after(SHIELD_MS, self.end_shield)

    def end_shield(self):
        self.shielded = False
        self.shield_id = None
        self.message = "Run!"
        if self.state in ("playing", "riddle"):
            self.draw_game()

    # ---------------- hammer ----------------
    def use_weapon(self):
        """SPACE: knock out the nearest cat within range. The other cat gets ANGRY."""
        if self.state != "playing" or not self.mouse_alive:
            return
        if not self.has_weapon:
            self.message = "No hammer yet! Find the hammer in the maze."
            self.draw_game()
            return
        px, py = self.player
        in_range = []
        for cat in self.guards:
            distance = abs(cat["pos"][0] - px) + abs(cat["pos"][1] - py)
            if distance <= WEAPON_RANGE:
                in_range.append((distance, cat))
        if not in_range:
            self.message = "No cat nearby! Get closer and press SPACE."
            self.draw_game()
            return
        target = min(in_range, key=lambda item: item[0])[1]
        if target["after_id"] is not None:
            self.root.after_cancel(target["after_id"])
        self.guards = [c for c in self.guards if c is not target]
        self.has_weapon = False
        self.score += KILL_POINTS
        if self.guards:
            for cat in self.guards:
                cat["angry"] = True
            self.message = f"POW! +{KILL_POINTS}. The other cat is ANGRY and faster!"
        else:
            self.message = f"POW! +{KILL_POINTS}. No more cats!"
        self.draw_game()

    # ------------------------------------------------------------------
    # INPUT
    # ------------------------------------------------------------------
    def on_key(self, event):
        key = event.keysym
        if key in ("r", "R"):
            self.start_game()
            return
        if key == "Return":
            if self.state == "welcome":
                self.start_game()
            elif self.state == "between":
                self.next_level()
            elif self.state == "over":
                if self.won:
                    self.start_game()
                else:
                    self.retry_level()
            return
        if self.state == "riddle":            # choose A / B / C (or 1 / 2 / 3)
            pick = ANSWER_KEYS.get(key.lower())
            if pick is not None and pick < len(self.choices):
                self.check_answer(self.choices[pick])
            return
        if self.state == "playing":
            if key == "space":
                self.use_weapon()
            elif key in DIRECTIONS:
                dx, dy = DIRECTIONS[key]
                self.move_player(dx, dy)

    def move_player(self, dx, dy):
        if not self.mouse_alive:              # waiting to respawn
            return
        nx, ny = self.player[0] + dx, self.player[1] + dy
        tile = self.grid[ny][nx]

        if tile == "#":                       # wall blocks movement
            return
        if tile == "D":
            if not self.has_key:              # locked door
                self.message = "The door is LOCKED. Find the key!"
                self.draw_game()
            else:                             # has key -> answer a riddle
                self.show_riddle()
            return

        self.player = [nx, ny]

        if tile == "C":
            self.score += 10
            self.grid[ny][nx] = "."
            self.message = "Yum! +10 cheese!"
        elif tile == "K":
            self.has_key = True
            self.score += 50
            self.grid[ny][nx] = "."
            self.message = "You got the key! Go to the door!"
        elif tile == "W":
            self.has_weapon = True
            self.grid[ny][nx] = "."
            self.message = "You got the HAMMER! Press SPACE near a cat."

        self.check_guard_hit()
        if self.state == "playing":
            self.draw_game()

    # ------------------------------------------------------------------
    # BUGTONG (RIDDLE) AT THE DOOR - the cats keep running while you choose!
    # ------------------------------------------------------------------
    def show_riddle(self):
        """Ask a random bugtong with 3 choices (A / B / C)."""
        question, answer, wrongs = random.choice(RIDDLES)
        self.riddle_question = question
        self.correct_answer = answer
        self.choices = [answer] + random.sample(wrongs, 2)
        random.shuffle(self.choices)
        self.state = "riddle"
        self.message = "Pick A, B or C! Hurry, the cats are coming!"
        self.draw_game()

    def check_answer(self, choice):
        """Correct opens the door. Wrong costs 1 life."""
        if self.state != "riddle":
            return
        if choice == self.correct_answer:
            self.score += 30
            bonus = calculate_bonus(self.time_left, self.lives)
            self.score += bonus
            if self.level_index == len(LEVELS) - 1:
                self.show_game_over(True)
            else:
                self.show_level_complete(bonus + 30)
        else:
            self.lives -= 1
            if self.lives <= 0:
                self.show_game_over(False, "Wrong answer! You ran out of lives.")
                return
            self.state = "playing"
            self.hint = "Mali! Touch the door again for a new bugtong."
            self.message = "Wrong answer! -1 life."
            self.draw_game()

    # ------------------------------------------------------------------
    # DRAWING
    # ------------------------------------------------------------------
    def draw_game(self):
        self.canvas.delete("all")
        self.draw_hud()
        for r, row in enumerate(self.grid):
            for c, tile in enumerate(row):
                x1 = c * CELL
                y1 = r * CELL + HUD_HEIGHT
                x2, y2 = x1 + CELL, y1 + CELL
                if tile == "#":
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["wall"],
                                                 outline="#2c2c54")
                    continue
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["floor"],
                                             outline="#d6d0bc")
                if tile == "C":
                    self.canvas.create_polygon(x1 + 8, y2 - 10, x2 - 8, y2 - 10, x2 - 8, y1 + 14,
                                               fill=COLORS["cheese"], outline="#b9770e", width=2)
                    self.canvas.create_oval(x1 + 20, y2 - 22, x1 + 25, y2 - 17, fill="#e0b800")
                elif tile == "K":
                    self.canvas.create_oval(x1 + 8, y1 + 10, x1 + 22, y1 + 24,
                                            fill=COLORS["key"], outline="#b7950b", width=2)
                    self.canvas.create_rectangle(x1 + 20, y1 + 15, x2 - 6, y1 + 19,
                                                 fill=COLORS["key"], outline="#b7950b")
                elif tile == "W":
                    self.canvas.create_rectangle(x1 + 17, y1 + 10, x1 + 23, y2 - 5,
                                                 fill="#8b5a2b", outline="black")       # handle
                    self.canvas.create_rectangle(x1 + 7, y1 + 5, x2 - 7, y1 + 17,
                                                 fill=COLORS["weapon"], outline="black", width=2)  # head
                elif tile == "D":
                    door_color = COLORS["door_open"] if self.has_key else COLORS["door_locked"]
                    self.canvas.create_rectangle(x1 + 4, y1 + 2, x2 - 4, y2 - 2,
                                                 fill=door_color, outline="black", width=2)
                    self.canvas.create_oval(x2 - 14, y1 + 18, x2 - 9, y1 + 23, fill="gold")

        for cat in self.guards:
            self.draw_cat(cat)
        if self.mouse_alive:
            self.draw_mouse(self.player[0], self.player[1])
        self.draw_bottom_bar()

    def draw_mouse(self, col, row):
        """Draw the player as a little gray mouse."""
        x1 = col * CELL
        y1 = row * CELL + HUD_HEIGHT
        c = COLORS["player"]
        if self.shielded:                                   # protection ring
            self.canvas.create_oval(x1 + 1, y1 + 1, x1 + 39, y1 + 39,
                                    outline=COLORS["shield"], width=3)
        self.canvas.create_line(x1 + 8, y1 + 30, x1 + 2, y1 + 36, fill="#e8a0a0", width=2)   # tail
        self.canvas.create_oval(x1 + 8, y1 + 4, x1 + 18, y1 + 14, fill=c, outline="black")   # ears
        self.canvas.create_oval(x1 + 22, y1 + 4, x1 + 32, y1 + 14, fill=c, outline="black")
        self.canvas.create_oval(x1 + 6, y1 + 10, x1 + 34, y1 + 36, fill=c, outline="black", width=2)
        self.canvas.create_oval(x1 + 14, y1 + 18, x1 + 18, y1 + 22, fill="black")            # eyes
        self.canvas.create_oval(x1 + 22, y1 + 18, x1 + 26, y1 + 22, fill="black")
        self.canvas.create_oval(x1 + 18, y1 + 27, x1 + 22, y1 + 31, fill="#e8a0a0")          # nose

    def draw_cat(self, cat):
        """Draw an orange cat. An ANGRY cat is red with angry eyebrows."""
        x1 = cat["pos"][0] * CELL
        y1 = cat["pos"][1] * CELL + HUD_HEIGHT
        c = COLORS["angry"] if cat["angry"] else COLORS["guard"]
        self.canvas.create_polygon(x1 + 7, y1 + 14, x1 + 9, y1 + 3, x1 + 18, y1 + 10,
                                   fill=c, outline="black", width=2)                          # ears
        self.canvas.create_polygon(x1 + 33, y1 + 14, x1 + 31, y1 + 3, x1 + 22, y1 + 10,
                                   fill=c, outline="black", width=2)
        self.canvas.create_oval(x1 + 5, y1 + 8, x1 + 35, y1 + 36, fill=c, outline="black", width=2)
        self.canvas.create_oval(x1 + 12, y1 + 16, x1 + 18, y1 + 23, fill="#f1c40f", outline="black")
        self.canvas.create_oval(x1 + 22, y1 + 16, x1 + 28, y1 + 23, fill="#f1c40f", outline="black")
        self.canvas.create_line(x1 + 15, y1 + 17, x1 + 15, y1 + 22, fill="black", width=2)   # slit pupils
        self.canvas.create_line(x1 + 25, y1 + 17, x1 + 25, y1 + 22, fill="black", width=2)
        self.canvas.create_polygon(x1 + 18, y1 + 26, x1 + 22, y1 + 26, x1 + 20, y1 + 29, fill="pink")
        for dy in (-1, 2):                                                                     # whiskers
            self.canvas.create_line(x1 + 2, y1 + 28 + dy * 2, x1 + 13, y1 + 28, fill="black")
            self.canvas.create_line(x1 + 38, y1 + 28 + dy * 2, x1 + 27, y1 + 28, fill="black")
        if cat["angry"]:                                                                       # eyebrows
            self.canvas.create_line(x1 + 10, y1 + 12, x1 + 18, y1 + 16, fill="black", width=3)
            self.canvas.create_line(x1 + 30, y1 + 12, x1 + 22, y1 + 16, fill="black", width=3)

    def draw_hud(self):
        self.canvas.create_rectangle(0, 0, self.width, HUD_HEIGHT, fill="#0f0f1e", outline="")
        hearts = "\u2665 " * self.lives
        key_text = "KEY: YES" if self.has_key else "KEY: NO"
        weapon_text = "HAMMER: YES (SPACE)" if self.has_weapon else "HAMMER: NO"
        time_color = COLORS["danger"] if self.time_left <= 15 else COLORS["text"]

        self.canvas.create_text(10, 14, anchor="w", fill=COLORS["text"],
                                text=f"Level {self.level_index + 1}/{len(LEVELS)}   Score: {self.score}",
                                font=("Arial", 12, "bold"))
        self.canvas.create_text(10, 36, anchor="w", fill=COLORS["key"] if self.has_key else "#95a5a6",
                                text=key_text, font=("Arial", 10, "bold"))
        self.canvas.create_text(90, 36, anchor="w", fill=COLORS["shield"] if self.has_weapon else "#95a5a6",
                                text=weapon_text, font=("Arial", 10, "bold"))
        self.canvas.create_text(self.width - 10, 14, anchor="e", fill=time_color,
                                text=f"Time: {format_time(self.time_left)}",
                                font=("Arial", 12, "bold"))
        self.canvas.create_text(self.width - 10, 36, anchor="e", fill=COLORS["danger"],
                                text=hearts, font=("Arial", 13, "bold"))
        self.canvas.create_text(self.width // 2 + 60, 14, fill="#bdc3c7",
                                text=self.message, font=("Arial", 9, "italic"), width=300)

    def draw_bottom_bar(self):
        """Bottom bar: a hint normally, or the bugtong with A / B / C buttons."""
        y0 = HUD_HEIGHT + self.maze_height
        cx = self.width // 2
        self.canvas.create_rectangle(0, y0, self.width, self.height, fill="#0f0f1e", outline="")
        if self.state == "riddle":
            self.canvas.create_text(cx, y0 + 30, text="BUGTONG: " + self.riddle_question,
                                    fill=COLORS["key"], width=self.width - 40,
                                    font=("Arial", 12, "bold"), justify="center")
            letters = "ABC"
            btn_w, gap = 180, 10
            for i, choice in enumerate(self.choices):         # loop over the choices
                bx = cx - btn_w - gap + i * (btn_w + gap)
                self.draw_button(bx, y0 + 80, btn_w, 36, f"{letters[i]}. {choice}",
                                 lambda c=choice: self.check_answer(c),
                                 tag=f"choice_{i}", size=12)
        else:
            self.canvas.create_text(cx, y0 + 55, text=self.hint, fill=COLORS["key"],
                                    width=self.width - 40, font=("Arial", 12, "bold"),
                                    justify="center")


# ----------------------------------------------------------------------
# PROGRAM ENTRY POINT
# ----------------------------------------------------------------------
def main():
    root = tk.Tk()
    MazeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()