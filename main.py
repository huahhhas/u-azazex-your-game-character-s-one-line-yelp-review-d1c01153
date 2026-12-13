import os

LINE = "★☆☆☆☆ He made me eat 47 raw cabbages mid-boss-fight to save the good potions 'for later' — later was my funeral, and he still had 99 elixirs. Would not be possessed again."

def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
