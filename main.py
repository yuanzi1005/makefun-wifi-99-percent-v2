"""The router explains why downloads die at 99%.

The joke: the router speaks like a petty bureaucrat — the last
megabytes need a ticket and a queue, while its own speed test
skips straight to the front.
"""

import os

# Ticket A-1047: the queue is real, the policy is not.
ENTRY = (
    "Per policy, 99% completes your quota. The final 4.2 MB "
    "requires ticket A-1047 and a fresh queue — currently behind "
    "my own speed test, which I waved through."
)

assert len(ENTRY) <= 180, len(ENTRY)
assert "\n" not in ENTRY


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
