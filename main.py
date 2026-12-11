"""Write the honest restart popup to /output/entry.txt.

Candidates considered, all under the 199-character gate:

1. Restart in 10 minutes: the update is a new icon, and your
   unsaved thesis is collateral damage.
2. Restart now or later; either way that 20-minute form resets.
3. This update fixes a bug you have never seen and costs you the
   tab with your train ticket in it.
4. We will restart during your presentation. Active hours are
   hours we chose, not you.
5. Snooze is decorative. This popup has already decided.
6. Your tabs are sacred, your work is unsaved, and this update is
   mostly a new shade of blue.
7. Restart required to install the update that reminds you to
   restart.

The winner pairs the two most painful truths: the update itself is
cosmetic (the Settings button moved again), and session restore
always resurrects every tab except the one that mattered. Both are
specific enough to sting and neither needs explaining.
"""

import os

LINE = (
    "Restart required in 10 minutes: this update mostly moves the "
    "Settings button. Your 40 tabs will be restored, except the "
    "one that mattered."
)


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
