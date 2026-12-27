# The Unionized Grinder — entry for
# u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268 (make.fun).
# A program that writes one funny line: the excuse a coffee machine gives,
# in its own voice, for being slow on a Monday morning.
# Deterministic: the same line bytes on every run, no randomness, no I/O
# besides the single output file. Pure standard library.
import os

LINE = (
    "My grinder unionized over the weekend; Monday's first shot is "
    "pending nine bars of pressure and a sincere apology to the beans."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
