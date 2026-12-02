
import os
import time
import random

# Terminal colors
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"

name = "Ian Christian Narito"
section = "IT32S1"
goal = "My goal is to learn and unlearn what I do not need to learn."

colors = [CYAN, GREEN, YELLOW, MAGENTA, BLUE]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def typing(text, delay=0.04):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def loading():
    print("\n")
    for i in range(31):
        bar = "█" * i + "░" * (30 - i)
        percent = int(i / 30 * 100)
        print(f"\r{CYAN}[{bar}] {percent}%{RESET}", end="", flush=True)
        time.sleep(0.06)
    print("\n")

def stars():
    for _ in range(15):
        print(
            random.choice(colors) +
            random.choice(["✦", "★", "✧", "✨", "✺"]) +
            RESET,
            end=" ",
            flush=True
        )
        time.sleep(0.1)
    print("\n")

def reveal(label, value, color):
    print()
    typing(color + BOLD + label + RESET, 0.04)
    typing(color + "➜ " + value + RESET, 0.035)

def main():
    clear()

    print(CYAN + BOLD)
    print("=" * 55)
    print("              WELCOME TO HELLO.PY")
    print("=" * 55)
    print(RESET)

    typing(YELLOW + "Initializing student profile..." + RESET)
    loading()

    print(MAGENTA + "\n✨ GETTING TO KNOW ME ✨" + RESET)
    stars()

    reveal("👤 NAME", name, CYAN)
    time.sleep(0.5)

    reveal("🎓 SECTION", section, GREEN)
    time.sleep(0.5)

    reveal("🎯 MY GOAL FOR THIS COURSE", goal, YELLOW)
    time.sleep(0.5)

    print("\n")
    typing(MAGENTA + "Preparing final presentation..." + RESET)
    loading()

    clear()

    print(YELLOW + BOLD)
    print("★" * 55)
    print("              STUDENT PROFILE")
    print("★" * 55)
    print(RESET)

    print()

    for i in range(3):
        color = colors[i % len(colors)]
        print(color + BOLD + f"  {name.center(48)}" + RESET)
        time.sleep(0.3)

    print()
    print(CYAN + "  SECTION: " + RESET + section)
    print()
    print(GREEN + "  MY GOAL:" + RESET)
    typing("  " + goal, 0.04)

    print("\n" + YELLOW + "★" * 55 + RESET)
    typing(MAGENTA + "     THANK YOU FOR YOUR ATTENTION! ✨" + RESET)
    print(YELLOW + "★" * 55 + RESET)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped.")
