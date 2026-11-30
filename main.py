"""Funniest Thing Your Washing Machine Would Say: the machine speaks.

Winner (117 characters):

    I know everything: your stains, your secrets, your size. I rinse,
    I spin, I say nothing. Your group chat could never.

Why it wins: the laugh lands in the first three words ("I know
everything"), every clause is built from this machine's own life
(stains, secrets, size learned from the laundry, rinse, spin), the
voice stays smug and loyal from start to finish, and the turn at the
end ("Your group chat could never") is a misdirect no fridge, kettle,
or doorbell could deliver, because only a washing machine reads your
life off your clothes and keeps quiet about it.

Candidates judged head to head against the judge's criteria, in
order: unmistakably washing machine voice, surprise turn or
misdirect, consistent voice and attitude, economical wording with
the laugh landing early, fresh angle.

1. (117) WINNER, see above.

2. (135) "You load me with your dirty laundry every week and I never
   tell a soul. Honestly, I am the most trustworthy relationship in
   this house."
   Loses to the winner: the loyalty turn is strong and machine
   specific, but the laugh arrives late, in the second sentence, and
   "most trustworthy relationship" is a warm observation rather than
   a punchline. Weaker on laugh landing early.

3. (123) "I rinse your secrets, spin your lies dry, and keep my
   mouth shut, which is more loyalty than your group chat ever gave
   you."
   Loses to the winner: same group chat turn, but it opens with a
   list instead of a hook, so the laugh lands later, and "spin your
   lies dry" is a cleverer phrase than a funnier one. Weaker on
   economy and early laugh.

4. (116) "I have seen things. Mostly your underwear. I rinse, I
   spin, I keep your secrets, and I never once judged the stains."
   Loses to the winner: the underwear turn is funny and the voice is
   theatrical, but "I have seen things" is a borrowed cop-show
   opening, and the ending trails off into a second joke instead of
   landing one turn. Weaker on freshness and on the final punch.

5. (126) "You think the spin cycle is for your clothes. It is my
   cardio, my therapy, and my one chance to scream without anyone
   hearing."
   Loses to the winner: the scream turn is vivid and machine
   specific, but it is a complaint about the job, not a joke only
   this machine could tell, and the three-item list spends words
   before the punch. Weaker on economy and on machine-eye surprise.

6. (92) "I spend my whole life going in circles for people who will
   not even empty me when I am done."
   Loses to the winner: "going in circles" is genuinely washing
   machine, but the line is a sigh, not a joke; there is no turn, no
   misdirect, and the ending is predictable from the first clause.
   Weakest on surprise.

7. (114) "I do not gossip. I just tumble your secrets around at high
   speed and spit them back out cleaner than I found them."
   Loses to the winner: the tumble verb is machine specific, but
   "I do not gossip" opens defensively, throat-clearing before the
   joke, and the ending explains itself instead of landing. Weaker
   on laugh landing early.

8. (110) "Every load is a fresh start, and every load ends the same
   way: you forgetting me for three days until I smell."
   Loses to the winner: the smell turn is true to the machine, but
   the setup is a platitude ("every load is a fresh start") any
   appliance could say, and the joke is a complaint with no
   misdirect. Weaker on washing machine voice and surprise.

9. (122) "My therapist says I need boundaries, but you keep loading
   me with your dirty laundry and expecting miracles in cold water."
   Loses to the winner: the therapist frame is a borrowed human
   joke, and "dirty laundry" does double duty as the whole punch,
   so the line leans on a pun instead of a machine-built turn.
   Weaker on freshness and machine voice.

10. (98) "You leave a coin in your pocket, I eat it, and somehow I
    am the one who gets blamed for the noise."
    Loses to the winner: the coin angle is a known washing machine
    complaint, close to stale, and the blame turn is telegraphed by
    "somehow", so the surprise is spent before the last clause.
    Weakest on freshness.

Revision note (second commit, hardening only): the draft validated
length, single line, em dash, and leading/trailing whitespace, but it
never rejected stray tab or control characters, so a copy-paste slip
could have shipped an invisible character inside the line; validate()
now rejects tabs and any other control character, and the docstring
now records the full head-to-head reasoning for the losing
candidates. The winning line itself is unchanged: the revision only
hardens the gate around it.
"""

import os

LINE = "I know everything: your stains, your secrets, your size. I rinse, I spin, I say nothing. Your group chat could never."


def validate(line):
    """Check the entry against the gate: 1-280 chars, one line, no em dash."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) < 1 or len(line) > 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\u2014" in line:
        raise ValueError("entry must not contain an em dash")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\t" in line or any(ord(c) < 32 for c in line):
        raise ValueError("entry must not contain tabs or control characters")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)
    # Verify the file back: contents must be exactly LINE.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise ValueError("verification failed: entry.txt does not match LINE")


if __name__ == "__main__":
    main()
