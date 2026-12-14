"""Write the one-line entry for the Life With AI Assistants bounty.

The gate accepts UTF-8 text of 1 to 140 characters in
/output/entry.txt. Standard library only.
"""

import os

# Revised after the first test run (124 chars): cut "assistant" and
# spelled-out "twenty" so the apology punch lands faster.
LINE = (
    "I told my AI to be brutally honest, then argued for 20 minutes "
    "until it apologized and agreed with me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
