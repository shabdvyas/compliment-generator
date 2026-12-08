#!/usr/bin/env python3
"""Compliment Generator - brighten someone's day with a genuine compliment.

Run:  python3 compliment_generator.py [--name NAME] [--count N] [--demo]
"""
import argparse
import random

OPENERS = [
    "You have", "Your", "I love how you", "You are", "There's something special about how you",
]
COMPLIMENTS = [
    "have the best laugh — it makes every room brighter.",
    "smile lights up the whole place.",
    "are smarter than you give yourself credit for.",
    "make hard things look easy.",
    "have a great sense of style.",
    "are an amazing listener.",
    "bring out the best in everyone around you.",
    "have a heart of gold.",
    "are braver than you believe.",
    "make ordinary days feel special.",
    "have incredible taste in music.",
    "are the kind of person everyone wants on their team.",
    "have a brilliant imagination.",
    "always know exactly what to say.",
    "make the world a better place just by being in it.",
    "have a wonderful sense of humour.",
    "are ridiculously talented.",
    "inspire people without even trying.",
    "have the patience of a saint.",
    "are simply unforgettable.",
]


def compliment(name=None):
    """Return one compliment, optionally addressed to a name."""
    text = random.choice(COMPLIMENTS)
    if name:
        return f"{name}, {text}"
    opener = random.choice(OPENERS)
    # Keep grammar simple: use the compliment text as-is for most cases.
    return text[0].upper() + text[1:]


def main():
    parser = argparse.ArgumentParser(description="Generate a compliment to share.")
    parser.add_argument("--name", help="Name of the person to compliment")
    parser.add_argument("--count", type=int, default=1, help="How many compliments")
    parser.add_argument("--demo", action="store_true", help="Non-interactive demo (3 compliments)")
    args = parser.parse_args()

    count = 3 if args.demo else max(1, args.count)
    for _ in range(count):
        print(f"💛 {compliment(args.name)}")


if __name__ == "__main__":
    main()
