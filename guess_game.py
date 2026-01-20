30#!/usr/bin/env python3
import random
import sys

def play_game(randint_func=random.randint, input_func=input, print_func=print):
    """guess_game"""
    while True:
        n = randint_func(1, 100)
        try:
            s = input_func("Please enter an integer from 1 to 100: ")
        except EOFError:
            print_func("Input ended, exiting.")
            return
            return
        s = s.strip()
        if not s:
            print_func("No input, please try again.")
            continue
        try:
            v = int(s)
        except ValueError:
            print_func("Please enter a valid integer.")
            continue

        if n == v:
            print_func("Equal — restarting.")
            continue
        # Per user request: if generated number is bigger, show "You win"; if smaller, "I win".
        if n > v:
            print_func(f"You win — generated number: {n}")
        else:
            print_func(f"I win — generated number: {n}")
        return


def _run_self_test():
    # simulate one equal round then a decisive round
    randint_values = [50, 60]
    inputs = ["50", "40"]
    outputs = []

    def fake_randint(a, b):
        return randint_values.pop(0)

    def fake_input(prompt=""):
        outputs.append(prompt)
        return inputs.pop(0)

    def fake_print(*args, **kwargs):
        outputs.append(" ".join(str(a) for a in args))

    play_game(randint_func=fake_randint, input_func=fake_input, print_func=fake_print)

    # check that outputs contain the equal message and a "You win" result
    joined = "\n".join(outputs)
    ok = "Equal — restarting." in joined and "You win" in joined
    print("Self-test output:")
    print(joined)
    if ok:
        print("Self-test passed")
        return 0
    else:
        print("Self-test failed")
        return 2


#!/usr/bin/env python3
import random
import sys
import time


def play_game(choice_func=random.choice, input_func=input, print_func=print, sleep_func=time.sleep):
    """Play a coin-flip guessing game.

    - Randomly choose 'heads' or 'tails'.
    - Prompt user to enter 'heads' or 'tails' (or 'h'/'t').
    - Show an ASCII flipping animation (uses `sleep_func`).
    - Reveal the result with an ASCII coin and declare winner.
    """
    valid = {"h": "heads", "t": "tails", "heads": "heads", "tails": "tails"}
    while True:
        result = choice_func(["heads", "tails"])
        try:
            s = input_func("Guess the coin (heads/tails): ")
        except EOFError:
            print_func("Input ended, exiting.")
            return
        if s is None:
            print_func("No input, please try again.")
            continue
        s = s.strip().lower()
        if not s:
            print_func("No input, please try again.")
            continue
        guess = valid.get(s)
        if not guess:
            print_func("Please enter 'heads' or 'tails' (or 'h'/'t').")
            continue

        # simple ASCII flip animation
        frames = ["Flipping coin.", "Flipping coin..", "Flipping coin...", "Flipping coin.."]
        for _ in range(3):
            for f in frames:
                print_func(f)
                sleep_func(0.08)

        # reveal ASCII coin
        if result == "heads":
            coin_art = (
                "  _______\n"
                " /       \\\n"
                "|  (HEAD)  |\n"
                " \\_______/\n"
            )
        else:
            coin_art = (
                "  _______\n"
                " /       \\\n"
                "|  (TAIL)  |\n"
                " \\_______/\n"
            )
        print_func(coin_art)

        if guess == result:
            print_func(f"You win — result: {result}")
        else:
            print_func(f"I win — result: {result}")
        return


def _run_self_test():
    # simulate a correct guess
    choices = ["heads"]
    inputs = ["heads"]
    outputs = []

    def fake_choice(seq):
        return choices.pop(0)

    def fake_input(prompt=""):
        outputs.append(prompt)
        return inputs.pop(0)

    def fake_print(*args, **kwargs):
        outputs.append(" ".join(str(a) for a in args))

    play_game(choice_func=fake_choice, input_func=fake_input, print_func=fake_print, sleep_func=lambda s: None)

    joined = "\n".join(outputs)
    ok = "You win" in joined and "HEAD" in joined.upper()
    print("Self-test output:")
    print(joined)
    if ok:
        print("Self-test passed")
        return 0
    else:
        print("Self-test failed")
        return 2


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        sys.exit(_run_self_test())
    try:
        play_game()
    except KeyboardInterrupt:
        print("Interrupted, exiting.")
