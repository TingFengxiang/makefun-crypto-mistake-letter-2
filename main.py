#!/usr/bin/env python3
"""Entry for make.fun "Write the Letter a Friend Needs After Their First Crypto Mistake" bounty.

Prints the entry text (533 characters, under the 700-character cap).
"""

# The letter is built from its four beats, so the comfort's shape is
# visible in the code as well as in the text:
#   - empathy: that sick feeling, shared, not judged
#   - the lesson: the mistake is not the loss, it is what you do next
#   - the plan: write it down fresh, then step away for a day
#   - the close: you are learning, and coffee beats checking the price again
SHARED_FEELING = (
    "Hey \u2014 I know that sick feeling in your stomach right now. Everyone who has ever "
    "touched crypto has felt it; I have too, more than once. "
)
ONE_THING_TO_KEEP = (
    "Here is the one thing worth keeping: the mistake is not the loss, it is what you do next. "
)
WRITE_IT_DOWN = (
    "Write down exactly what happened, how much, and why, while it is fresh, then step away "
    "for a day before you touch anything again. Money comes back. Lessons only stick if you let them. "
)
COFFEE_NOT_PRICE = (
    "You are not stupid, you are learning, and I am proud you told me. Now let us get coffee and "
    "not check the price for a week."
)

BEATS = (SHARED_FEELING, ONE_THING_TO_KEEP, WRITE_IT_DOWN, COFFEE_NOT_PRICE)


def letter() -> str:
    return "".join(BEATS)


if __name__ == "__main__":
    print(letter())
