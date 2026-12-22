import os

# Text From Dad: one line, at most 160 characters, that a dad
# fires back at his kid. The comedy is in the dad-text grammar:
# full stops where question marks belong, a grocery check-in
# relayed for Mum, a phone sending every word twice, and a
# sign-off on a text message. 121 characters, inside the gate.
LINE = (
    "Your mother and I are at the store. Do you need anything. "
    "Also how do I stop this phone from sending every word twice. Dad"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
