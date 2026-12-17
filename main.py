"""Write one cat out-of-office auto-reply line to /output/entry.txt.

Candidates considered:
- "My human is on vacation until Monday. Until then, I am the
  emergency contact, and my policy is simple: if it isn't food,
  it isn't an emergency." Clean OOO framing, but the food-is-the-
  only-priority beat is one any pet could deliver.
- "My owner is on vacation, so I'm forwarding all mail to the
  cardboard box, where I'll sit on it until it becomes less
  urgent." Good image, but the box is close to a stock cat prop.
- "My owner is on vacation and left an automatic feeder. I have
  already eaten Thursday. If he asks, the machine did it." Fresh,
  though the time joke needs a beat to parse.
- A cat running a double-breakfast scam on the neighbor who feeds
  it while the owner is away: specific, manipulative, unmistakably
  feline, and not a stock nap/pun/mouse joke. This one won.

Revision after the first run: v1 shipped the emergency-contact
line, and reading it back it was a generic pet joke in office
clothing. The final line swaps the abstract policy for a concrete
crime in progress -- the cat has already been fed, has lied about
it, and is recruiting the reader -- and opens with "Auto-reply:"
so the subject lands in the first word. It ends flat on the
instruction not to check, which is the confession.
"""

from pathlib import Path

LINE = (
    "Auto-reply: my owner is on vacation. The neighbor fed me at "
    "six, but I told her I hadn't eaten since Tuesday. Send a "
    "second breakfast and do not check with her."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
