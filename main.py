"""Cat's Out-of-Office: one-line auto-reply written by the cat."""

import os

TEXT = "Dave, my human, is on vacation. I booked him a vet appointment for Monday. He doesn't know. Neither did I, last time."


def main():
    # Grader runs with /output; local runs may redirect via env.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
