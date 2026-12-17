"""Cat's Out-of-Office: the cat delegated the inbox to the dog.

One auto-reply line (190 of the 200-character gate), written
deterministically to /output/entry.txt on every run.
"""

import os

LINE = (
    "Auto-reply: my human is on vacation, so I forwarded your email to "
    "the dog. He cannot read, has eaten the attachment, and is now "
    "sitting by the door expecting a promotion. I remain in charge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
