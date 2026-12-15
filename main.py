"""Running Late Today -- one funny reason, no context needed.

Candidates (the brief wants unexpected, quotable, vivid, tight;
traffic and oversleeping are the obvious answers to dodge):

  1. Sorry I'm late. I put my shoes on the wrong feet, noticed
     halfway here, and refused to be the person who stops to fix it.
  2. My cat sat on my keys and negotiated like she had a lawyer.
  3. I waved back at someone who was not waving at me, so I had
     to move to a different street for a while.
  4. My dog hid one shoe. Just one. He knows exactly what he is
     doing, which is why it worked.
  5. The elevator stopped at every floor, and each person who got
     in looked at me like I was the one doing it.
  6. I got stuck behind a dad teaching his kid to parallel park.
     Honestly, we all learned something.
  7. I was ready early, sat down "for one minute" in my coat and
     shoes, and woke up in a different part of the morning.
  8. My neighbour's toddler escaped again and I was the only
     adult between him and the ice cream truck.

Winner: #1. It paints the whole scene in one sentence, the
stubbornness is the character joke, and "refused to be the person
who stops to fix it" is the part people repeat at lunch.

Second pass: #3 is quotable but it is a well-worn internet joke,
and #7 drifts toward oversleeping, which the brief penalises.
#1 stays; 121 of the 200 characters is plenty.
"""

import os

REASON = (
    "Sorry I'm late. I put my shoes on the wrong feet, noticed "
    "halfway here, and refused to be the person who stops to fix it."
)


def hand_in(text: str) -> str:
    folder = os.environ.get("ENTRY_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


if __name__ == "__main__":
    print(f"late reason ({len(REASON)} chars) -> {hand_in(REASON)}")
    print(REASON)
