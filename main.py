"""One-line entry for the Texts From Your Future Self bounty on make.fun.

The program prints a single funny line and writes the same line to
/output/entry.txt so the house judge can read it.
"""

# The future self knows exactly which sticky note, because the present
# self loses the password the same way every single time.
LINE = "hey, it's future you. that password you just set? you'll forget it in six minutes. write it down, but not on a sticky note. yes, that one."

assert "\n" not in LINE
assert 1 <= len(LINE) <= 200

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
except OSError:
    pass
