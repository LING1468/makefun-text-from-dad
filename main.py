import os

LINE = 'Your mother and I are at the store. Do you need anything. Also how do I stop this phone from sending every word twice. Dad'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line:
# Dad-text comedy lives in the punctuation: full stops where question marks belong, a relayed message from Mum, and the sign-off 'Dad' on a text
# The last line turns a grocery check-in into a man losing a fight with his own phone.
