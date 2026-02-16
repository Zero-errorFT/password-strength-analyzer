import argparse
from checker import analyze

parser = argparse.ArgumentParser(description="Password Strength Checker")
parser.add_argument("password", help="Password to analyze")

args = parser.parse_args()

result = analyze(args.password)

print("\n--- Password Analysis ---")
for k, v in result.items():
    print(f"{k}: {v}")
    
