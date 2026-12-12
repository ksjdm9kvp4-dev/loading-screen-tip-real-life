# SPDX-License-Identifier: MIT
"""Write one loading-screen tip for surviving everyday adult life."""

import os

# Refined from a fridge/respawn draft: that theme is likely saturated in a
# large field, so this keeps the specific adult chore and clean turn but
# lands on a more distinctive, quotable image.
TIP = (
    "Tip: Throw out your junk-drawer batteries; they're all dead, "
    "and you're just curating a tiny museum of optimism."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
