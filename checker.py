import re
import math


def calculate_entropy(password):
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32

    if pool == 0:
        return 0

    return round(len(password) * math.log2(pool), 2)


def check_rockyou(password):
    try:
        with open("wordlists/rockyou.txt", "r", encoding="latin-1") as f:
            for line in f:
                if password.strip() == line.strip():
                    return True
        return False
    except:
        return False


def estimate_crack_time(entropy, guesses_per_second=1e9):
    combinations = 2 ** entropy
    seconds = combinations / guesses_per_second
    years = seconds / (60 * 60 * 24 * 365)
    return round(years, 2)


def analyze(password):
    entropy = calculate_entropy(password)
    found = check_rockyou(password)
    crack_years = estimate_crack_time(entropy)

    return {
        "length": len(password),
        "entropy": entropy,
        "found_in_rockyou": found,
        "estimated_crack_time_years": crack_years,
        "strength": "Extremely Weak" if found else
                    "Weak" if entropy < 40 else
                    "Moderate" if entropy < 60 else
                    "Strong"
    }