import os

# Technique: one-star receipt — the wallet reviews its owner with 2 a.m. and breakfast specifics only it witnessed.

LINE = "★☆☆☆☆ At 2 a.m. he emptied me for a 'limited' game skin, then blamed me at breakfast for the gym subscription he hasn't opened since spring."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
