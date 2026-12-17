import json
import os
import random
import sys
import time

if os.name == "nt":
    import msvcrt
else:
    import select
    import termios
    import tty

HIGHSCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "snake_highscore.json")

MODES = [
    ("KLASYCZNY", "Sciany planszy sa smiertelne. Czysta klasyka."),
    ("PORTAL", "Przelot przez krawedz przenosi na druga strone."),
    ("PRZESZKODY", "Bloki na mapie + stopniowe przyspieszanie."),
]


class InputReader:
    def __init__(self):
        self.is_windows = os.name == "nt"
        self.old_settings = None

    def __enter__(self):
        if not self.is_windows:
            self.fd = sys.stdin.fileno()
            self.old_settings = termios.tcgetattr(self.fd)
            tty.setcbreak(self.fd)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if not self.is_windows and self.old_settings is not None:
            termios.tcsetattr(self.fd, termios.TCSADRAIN, self.old_settings)

    def read_keys(self):
        keys = set()
        if self.is_windows:
            while msvcrt.kbhit():
                ch = msvcrt.getch()
                if ch in (b"\x00", b"\xe0"):
                    ext = msvcrt.getch()
                    if ext == b"K":
                        keys.add("LEFT")
                    elif ext == b"M":
                        keys.add("RIGHT")
                    elif ext == b"H":
                        keys.add("UP")
                    elif ext == b"P":
                        keys.add("DOWN")
                else:
                    try:
                        decoded = ch.decode("utf-8", errors="ignore").lower()
                        if decoded:
                            keys.add(decoded)
                    except Exception:
                        pass
        else:
            while select.select([sys.stdin], [], [], 0)[0]:
                ch = sys.stdin.read(1)
                if ch == "\x1b":
                    if select.select([sys.stdin], [], [], 0.005)[0]:
                        seq = sys.stdin.read(2)
                        if seq == "[D":
                            keys.add("LEFT")
                        elif seq == "[C":
                            keys.add("RIGHT")
                        elif seq == "[A":
                            keys.add("UP")
                        elif seq == "[B":
                            keys.add("DOWN")
                    else:
                        keys.add("ESC")
                else:
                    keys.add(ch.lower())
        return keys


def load_highscores():
    default = {"KLASYCZNY": 0, "PORTAL": 0, "PRZESZKODY": 0}
    try:
        if os.path.exists(HIGHSCORE_FILE):
            with open(HIGHSCORE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for k in default:
                    if isinstance(data.get(k), int):
                        default[k] = data[k]
    except Exception:
        pass
    return default


def save_highscores(scores):
    try:
        with open(HIGHSCORE_FILE, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=2)
    except Exception:
        pass


class SnakeGame:
    def __init__(self):
        self.board_w = 44
        self.board_h = 20
        self.highscores = load_highscores()
        self.state = "MENU"
        self.menu_idx = 0
        self.mode_name = "KLASYCZNY"
        self.reset_match("KLASYCZNY")

    def reset_match(self, mode_name):
        self.mode_name = mode_name
        cx = self.board_w // 2
        cy = self.board_h // 2
        self.snake = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.pending_growth = 0

        self.obstacles = set()
        if self.mode_name == "PRZESZKODY":
            self.generate_obstacles()

        self.food = None
        self.bonus_food = None
        self.bonus_cooldown = random.uniform(5.0, 9.0)
        self.spawn_food()

        self.score = 0
        self.eaten_count = 0
        self.move_timer = 0.0
        self.base_step = 0.135 if self.mode_name != "PRZESZKODY" else 0.125
        self.status_msg = "WASD / Strzalki: ruch | P: pauza | SPACJA: turbo | Q: wyjscie"

    def generate_obstacles(self):
        safe_zone = set()
        cx = self.board_w // 2
        cy = self.board_h // 2
        for dx in range(-4, 6):
            for dy in range(-3, 4):
                safe_zone.add((cx + dx, cy + dy))

        patterns = [
            [(6, 4), (7, 4), (8, 4), (6, 5)],
            [(self.board_w - 7, 4), (self.board_w - 8, 4), (self.board_w - 9, 4), (self.board_w - 7, 5)],
            [(6, self.board_h - 5), (7, self.board_h - 5), (8, self.board_h - 5), (6, self.board_h - 6)],
            [(self.board_w - 7, self.board_h - 5), (self.board_w - 8, self.board_h - 5), (self.board_w - 9, self.board_h - 5), (self.board_w - 7, self.board_h - 6)],
        ]
        for group in patterns:
            for pt in group:
                if pt not in safe_zone and 1 <= pt[0] < self.board_w - 1 and 1 <= pt[1] < self.board_h - 1:
                    self.obstacles.add(pt)

        attempts = 0
        while len(self.obstacles) < 24 and attempts < 200:
            attempts += 1
            x = random.randint(2, self.board_w - 3)
            y = random.randint(2, self.board_h - 3)
            if (x, y) not in safe_zone and (x, y) not in self.snake:
                self.obstacles.add((x, y))

    def occupied_cells(self):
        occ = set(self.snake) | self.obstacles
        if self.food is not None:
            occ.add(self.food)
        if self.bonus_food is not None:
            occ.add((self.bonus_food[0], self.bonus_food[1]))
        return occ

    def spawn_food(self):
        occ = self.occupied_cells()
        free = [
            (x, y)
            for x in range(self.board_w)
            for y in range(self.board_h)
            if (x, y) not in occ
        ]
        self.food = random.choice(free) if free else None

    def spawn_bonus_food(self):
        occ = self.occupied_cells()
        free = [
            (x, y)
            for x in range(self.board_w)
            for y in range(self.board_h)
            if (x, y) not in occ
        ]
        if free:
            bx, by = random.choice(free)
            self.bonus_food = (bx, by, 7.5)

    def current_step_interval(self, turbo=False):
        speed_bonus = min(0.065, self.eaten_count * 0.0022)
        interval = max(0.048, self.base_step - speed_bonus)
        if turbo:
            interval *= 0.62
        return interval

    def set_direction(self, new_dir):
        dx, dy = new_dir
        cur_dx, cur_dy = self.direction
        if len(self.snake) > 1 and (dx == -cur_dx and dy == -cur_dy):
            return
        self.next_direction = (dx, dy)

    def update(self, dt, keys):
        if "q" in keys or "ESC" in keys:
            return False

        if self.state == "MENU":
            if "w" in keys or "UP" in keys:
                self.menu_idx = (self.menu_idx - 1) % len(MODES)
            if "s" in keys or "DOWN" in keys:
                self.menu_idx = (self.menu_idx + 1) % len(MODES)
            if "\r" in keys or "\n" in keys or " " in keys:
                chosen_mode = MODES[self.menu_idx][0]
                self.reset_match(chosen_mode)
                self.state = "PLAYING"
            return True

        if self.state == "GAMEOVER":
            if "r" in keys:
                self.reset_match(self.mode_name)
                self.state = "PLAYING"
            elif "m" in keys:
                self.state = "MENU"
            return True

        if "p" in keys:
            if self.state == "PLAYING":
                self.state = "PAUSED"
                self.status_msg = "PAUZA — wcisnij [P], aby wznowic"
                return True
            elif self.state == "PAUSED":
                self.state = "PLAYING"
                self.status_msg = "Gra wznowiona!"
                return True

        if self.state == "PAUSED":
            if "r" in keys:
                self.reset_match(self.mode_name)
                self.state = "PLAYING"
            return True

        if "w" in keys or "UP" in keys:
            self.set_direction((0, -1))
        elif "s" in keys or "DOWN" in keys:
            self.set_direction((0, 1))
        elif "a" in keys or "LEFT" in keys:
            self.set_direction((-1, 0))
        elif "d" in keys or "RIGHT" in keys:
            self.set_direction((1, 0))

        turbo = " " in keys

        if self.bonus_food is not None:
            bx, by, btimer = self.bonus_food
            btimer -= dt
            if btimer <= 0:
                self.bonus_food = None
                self.bonus_cooldown = random.uniform(6.0, 10.0)
            else:
                self.bonus_food = (bx, by, btimer)
        else:
            self.bonus_cooldown -= dt
            if self.bonus_cooldown <= 0:
                self.spawn_bonus_food()

        self.move_timer += dt
        step_interval = self.current_step_interval(turbo=turbo)

        while self.move_timer >= step_interval and self.state == "PLAYING":
            self.move_timer -= step_interval
            self.step_snake()

        return True

    def step_snake(self):
        self.direction = self.next_direction
        hx, hy = self.snake[0]
        nx = hx + self.direction[0]
        ny = hy + self.direction[1]

        if self.mode_name == "PORTAL":
            nx %= self.board_w
            ny %= self.board_h
        else:
            if nx < 0 or nx >= self.board_w or ny < 0 or ny >= self.board_h:
                self.trigger_gameover("Uderzenie w sciane planszy!")
                return

        if (nx, ny) in self.obstacles:
            self.trigger_gameover("Zderzenie z przeszkoda!")
            return

        will_grow = self.pending_growth > 0 or (self.food == (nx, ny)) or (
            self.bonus_food is not None and (self.bonus_food[0], self.bonus_food[1]) == (nx, ny)
        )
        body_to_check = self.snake if will_grow else self.snake[:-1]

        if (nx, ny) in body_to_check:
            self.trigger_gameover("Ugryzles wlasny ogon!")
            return

        self.snake.insert(0, (nx, ny))

        ate_something = False
        if self.food == (nx, ny):
            self.score += 10
            self.eaten_count += 1
            self.pending_growth += 1
            ate_something = True
            self.status_msg = "+10 pkt! Dlugosc rosnie."
            self.spawn_food()

        if self.bonus_food is not None and (self.bonus_food[0], self.bonus_food[1]) == (nx, ny):
            _, _, rem = self.bonus_food
            pts = 25 + int(rem * 5)
            self.score += pts
            self.eaten_count += 2
            self.pending_growth += 2
            ate_something = True
            self.bonus_food = None
            self.bonus_cooldown = random.uniform(7.0, 11.0)
            self.status_msg = f"ZLOTA PREMIA +{pts} pkt!"

        if self.pending_growth > 0:
            self.pending_growth -= 1
        elif not ate_something:
            self.snake.pop()

        if self.score > self.highscores.get(self.mode_name, 0):
            self.highscores[self.mode_name] = self.score
            save_highscores(self.highscores)

    def trigger_gameover(self, reason):
        self.state = "GAMEOVER"
        self.status_msg = f"{reason} [R] = restart | [M] = menu"

    def render(self):
        reset = "\x1b[0m"
        cyan = "\x1b[96m"
        green = "\x1b[92m"
        bright_green = "\x1b[1;92m"
        red = "\x1b[91m"
        yellow = "\x1b[93m"
        gray = "\x1b[90m"
        white = "\x1b[97m"

        lines = []

        if self.state == "MENU":
            lines.append(f"{bright_green}=== SNAKE CONSOLE EDITION ==={reset}")
            lines.append("")
            lines.append(f"{white}Wybierz tryb gry (W/S lub Strzalki, ENTER/SPACJA aby zaczac):{reset}")
            lines.append("")
            for idx, (m_name, m_desc) in enumerate(MODES):
                best = self.highscores.get(m_name, 0)
                prefix = f"{yellow} > " if idx == self.menu_idx else "   "
                color = f"{yellow}" if idx == self.menu_idx else f"{white}"
                lines.append(f"{prefix}{color}{m_name:<12}{reset} — {m_desc}  {cyan}[Rekord: {best}]{reset}")
            lines.append("")
            lines.append(f"{gray}Sterowanie: WASD / Strzalki = ruch | SPACJA = turbo | P = pauza | Q = wyjscie{reset}")
            sys.stdout.write("\x1b[H" + "\n".join(lines) + "\x1b[J")
            sys.stdout.flush()
            return

        best = self.highscores.get(self.mode_name, 0)
        bonus_info = f"{yellow}ZLOTO: {self.bonus_food[2]:.1f}s{reset}" if self.bonus_food else f"{gray}ZLOTO: --{reset}"
        hud = (
            f"{white}TRYB:{reset} {cyan}{self.mode_name}{reset} | "
            f"{white}PUNKTY:{reset} {bright_green}{self.score:4d}{reset} | "
            f"{white}REKORD:{reset} {yellow}{best:4d}{reset} | "
            f"{white}DLUGOSC:{reset} {white}{len(self.snake):3d}{reset} | {bonus_info}"
        )
        lines.append(hud)

        top_border = f"{cyan}╔" + ("══" * self.board_w) + f"╗{reset}"
        lines.append(top_border)

        snake_set = set(self.snake)
        head_pos = self.snake[0]
        bonus_pos = (self.bonus_food[0], self.bonus_food[1]) if self.bonus_food else None

        for y in range(self.board_h):
            row_chars = [f"{cyan}║{reset}"]
            for x in range(self.board_w):
                pt = (x, y)
                if pt == head_pos:
                    row_chars.append(f"{bright_green}██{reset}")
                elif pt in snake_set:
                    row_chars.append(f"{green}▓▓{reset}")
                elif pt in self.obstacles:
                    row_chars.append(f"{gray}▒▒{reset}")
                elif pt == self.food:
                    row_chars.append(f"{red}●●{reset}")
                elif pt == bonus_pos:
                    row_chars.append(f"{yellow}★ {reset}")
                else:
                    row_chars.append("  ")
            row_chars.append(f"{cyan}║{reset}")
            lines.append("".join(row_chars))

        bot_border = f"{cyan}╚" + ("══" * self.board_w) + f"╝{reset}"
        lines.append(bot_border)
        lines.append(f"{white}{self.status_msg}{reset}")

        if self.state == "GAMEOVER":
            lines.append(f"{red}KONIEC GRY! Wynik: {self.score} | Wcisnij [R] aby zagrac ponownie lub [M] dla menu.{reset}")

        sys.stdout.write("\x1b[H" + "\n".join(lines) + "\x1b[J")
        sys.stdout.flush()


def main():
    game = SnakeGame()
    sys.stdout.write("\x1b[2J\x1b[?25l")
    sys.stdout.flush()
    last_time = time.perf_counter()

    try:
        with InputReader() as reader:
            while True:
                now = time.perf_counter()
                dt = min(0.08, now - last_time)
                last_time = now

                keys = reader.read_keys()
                if not game.update(dt, keys):
                    break

                game.render()
                time.sleep(0.02)
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()