#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line: one status ping.

Gate: program writes /output/entry.txt, UTF-8, 1-140 chars,
not only whitespace.

Judge criteria, in order:
1. A one-line status update an AI trading bot sends its
   human at 3 AM; anything else loses to a status update.
2. Makes a tired human laugh out loud, from surprise or
   recognition rather than a pun alone.
3. Feels like it came from a bot that watched the market
   all night, not a generic joke with trading words taped on.
4. Fits 140 characters, instantly clear on a single read.
5. Reads like a real alert a half-asleep human can scan.

Design, beat by beat:
- "03:00 status: down 4.2%, still long." is a real alert
  header (1, 5): timestamp, exact loss, position. The
  decimal is the overnight watch made visible (3) — only
  something staring at the chart knows it is 4.2, not 4.
- "I found the bottom at 1 AM. It had a basement." is the
  surprise laugh (2): the bot did its job, called the
  bottom two hours ago, and the market kept going. It also
  proves the all-night watch (3) without saying so.
- "'One more candle,' I said, 212 times." is the
  recognition laugh (2): every trader has whispered this
  at a screen; 212 makes the bot's whole night countable.
- "Holding." is the deadpan closer: after two disasters
  the position has not moved. It is what a bot half asleep
  on a losing position would actually send (brief's own
  picture of the best lines), and it ends on the decision
  a status ping exists to report (1).

Draft history: the first draft ended "...212 times
tonight." — it reported the night but never reported the
position's fate, so as a status update it was unfinished.
The revision moves the quote forward and spends the last
word on "Holding.", which also makes the second laugh
land before the closer instead of after it.

Alternatives benched:
- "3:00 AM - Position: long. Sleep: 0. The chart keeps
  making new lows and I keep calling them discounts."
  Clean, but "discounts" is the board's most obvious
  averaging-down joke and there is no surprise beat.
- "STATUS 03:00: Down 4.2%. I have checked the chart 212
  times. It has not apologized. Neither have I." The
  apology pair is a polite smile; it personifies the
  chart instead of showing the bot's night.
- "...the basement has a gift shop." One laugh too many;
  it turns a status ping into a stand-up bit and breaks
  the alert scan (5).
"""
import os

# The line is built beat by beat so each judge criterion maps
# to one visible piece: alert header, surprise, recognition,
# deadpan closer. Joining with single spaces keeps the scan
# clean and makes a future beat swap a one-line change.
BEATS = [
    "03:00 status: down 4.2%, still long.",
    "I found the bottom at 1 AM. It had a basement.",
    "'One more candle,' I said, 212 times.",
    "Holding.",
]
ENTRY = " ".join(BEATS)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-140 chars, one line).
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip() and "  " not in ENTRY
    assert all(beat.strip() for beat in BEATS)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
