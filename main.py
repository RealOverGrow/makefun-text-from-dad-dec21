import os

# Candidates drafted (first discarded as presumed taken):
# 1. Ok. Check your oil. -Dad  [DISCARDED]
# 2. OK. Also the porch light has been on since Tuesday, turn it off
#    when you get home. -Dad
# 3. Congrats on the promotion. Did you ever rotate those tires?
#    Do it Saturday before the price goes up. -Dad
# 4. Sounds good. THERMOSTAT IS AT 74. I set it back to 68 and put
#    a sticky note on it. -Dad
# 5. Great news about the baby. Your gutters are full of leaves,
#    I cleaned the front ones and left the ladder out. -Dad
# 6. Ok love you too. Your car sounded low on oil Sunday, I topped
#    it off and left the dipstick rag on your seat. -Dad
# 7. Proud of you. Also you left every light in the house on,
#    I turned them off and labeled the switches. -Dad
# 8. OK. Call your mother, she thinks the thumbs-up means you're
#    mad, and check the spare tire pressure. -Dad
# Winner: canonical thermostat archetype, ALL-CAPS fragment,
# sign-off, last clause an action Dad already took.
LINE = (
    "Sounds good. THERMOSTAT WAS AT 74. I set it back to 68, "
    "taped over the dial, and left the manual on your pillow. -Dad"
)


def main():
    # Gate: one short line, at most 160 characters, ASCII, single line.
    assert 1 <= len(LINE.encode("ascii")) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
