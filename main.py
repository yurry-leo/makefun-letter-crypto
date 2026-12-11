"""Write a short letter to a friend after their first crypto mistake."""

LETTER = """Hey —

Put the phone face-down tonight. Not forever. Just tonight.

I know the worst part isn't only the money. It's replaying that one tap, imagining the smarter you who would've known. I've done it too — refreshing a red chart at 2 a.m. as if staring could negotiate.

Keep one lesson: never make the second trade to fix the feelings from the first. That's how a mistake charges rent in your head. Sleep. Tomorrow, write what you believed, what happened, and what you must see before risking more. If the page stays blank, wait.

You told me instead of hiding. That matters. This isn't proof you're bad with money. It's your first honest page — keep it, and we'll turn it together.

— me
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
