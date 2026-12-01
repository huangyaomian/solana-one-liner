import os
TEXT = "Solana is the internet's fast lane for money and apps: send cash worldwide in seconds for pennies, collect digital art, or build something of your own \u2014 no bank account required."
assert 1 <= len(TEXT) <= 200, len(TEXT)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
