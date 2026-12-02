
import os
import time
import random
import sys

# CHANGE YOUR NAME HERE
NAME = "IAN CHRISTIAN NARITO"

# ANSI COLORS
COLORS = [
    "\033[91m", "\033[93m", "\033[92m",
    "\033[96m", "\033[94m", "\033[95m"
]
RESET = "\033[0m"
BOLD = "\033[1m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def rainbow_text(text):
    for i, char in enumerate(text):
        color = COLORS[i % len(COLORS)]
        print(color + BOLD + char + RESET, end="", flush=True)
    print()

def loading():
    print("\n")
    for i in range(31):
        bar = "█" * i + "░" * (30-i)
        print(f"\r{COLORS[i % 6]}[{bar}] {i*100//30}%{RESET}", end="", flush=True)
        time.sleep(0.06)
    print("\n")

def stars():
    clear()
    for _ in range(35):
        x = random.randint(0, 60)
        y = random.randint(0, 15)
        print("\033[96m✨", end="")
        time.sleep(0.04)
    print("\n\n")

def matrix():
    clear()
    chars = "010101010101XYZABC"
    for _ in range(12):
        line = "".join(random.choice(chars) for _ in range(65))
        print("\033[92m" + line + RESET)
        time.sleep(0.12)

def glitch():
    clear()
    for _ in range(10):
        print(random.choice(COLORS) + 
              "".join(random.choice("!@#$%^&*01") for _ in range(25))
              + RESET)
        time.sleep(0.08)

def fireworks():
    clear()
    for _ in range(6):
        print("\n")
        print(" " * random.randint(5, 25) +
              random.choice(["🎆", "✨", "💥", "🌟", "🎇"]))
        time.sleep(0.25)

def reveal_name():
    clear()

    print("\n\n")
    print("\033[96m" + " " * 15 + "★ ★ ★ ★ ★" + RESET)
    time.sleep(0.5)

    print("\n")
    for char in NAME:
        rainbow_text(char)
        time.sleep(0.3)

    print("\n\n")

    # Flashing name
    for _ in range(6):
        print("\033[95m" + BOLD + NAME.center(40) + RESET)
        time.sleep(0.2)
        print("\033[96m" + BOLD + NAME.center(40) + RESET)
        time.sleep(0.2)

    print("\n")

def main():
    clear()

    print("\033[96m")
    print("==========================================")
    print("          INITIALIZING SYSTEM")
    print("==========================================")
    print(RESET)

    loading()

    print("\n✨ Preparing something special...")
    time.sleep(1)

    stars()

    print("\033[93m")
    print("        WELCOME TO MY WORLD!")
    print(RESET)
    time.sleep(1.5)

    matrix()
    glitch()
    fireworks()

    reveal_name()

    print("\033[93m")
    print("==========================================")
    print("          LEGENDARY NAME REVEAL")
    print("==========================================")
    print(RESET)

    print("\n")
    for i in range(5):
        rainbow_text("       ★ " + NAME + " ★")
        time.sleep(0.4)

    print("\n\033[92m")
    print("       PROGRAM COMPLETED!")
    print(RESET)

    print("\n✨ Thanks for watching! ✨\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAnimation stopped!")
