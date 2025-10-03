"""
password_generator.py
Generate a random password with options for length and character sets.

Usage:
    python3 password_generator.py           # default 12 chars, mixed sets
    python3 password_generator.py 16        # 16 chars
"""

import random
import string
import sys

def generate_password(length: int = 12) -> str:
    if length < 4:
        raise ValueError("Length must be at least 4")

    # Ensure at least one from each set, then fill the rest randomly
    sets = [string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#$%^&*()-_=+[]{};:,.?/"]
    # start with one char from each set
    pwd = [random.choice(s) for s in sets]
    # pool of all allowed chars
    pool = "".join(sets)
    pwd += random.choices(pool, k=length - len(pwd))
    random.shuffle(pwd)
    return "".join(pwd)

if __name__ == "__main__":
    try:
        n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
        print(generate_password(n))
    except Exception as e:
        print(f"Error: {e}")
        print("Usage: python3 password_generator.py [length]")
