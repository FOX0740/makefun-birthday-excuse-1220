#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Entry for the make.fun competition
``u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b``.

The brief asks for one line: the funniest excuse for forgetting a
birthday, simple, original, and human, at most 200 characters.  The
sealed gate accepts UTF-8 text of 1 to 200 characters that is not
only white space, so this program keeps the line comfortably inside
that window and validates it before writing anything.

Comedy notes, because a one-liner is all structure:

* The excuse does not deny the crime or blame a calendar app; it
  confesses to something more embarrassing and more believable --
  the birthday wish was delivered, out loud, to nobody, in the
  shower.  Everyone has rehearsed a message in the shower and felt
  the strange relief of having "said it".
* "with genuine emotion" is the defensive detail that sells it:
  the speaker is not claiming the thought counted, they are
  insisting the performance was heartfelt, which makes the failure
  worse and funnier.
* "my brain filed it under 'sent'" borrows the language of email
  folders for a memory error, which is exactly how a modern brain
  would misfile a spoken-aloud intention.
* The punchline escalates one step past the excuse: "it even waited
  for your reply."  The brain did not just mark the message sent,
  it sat there expecting an answer -- turning a forgotten birthday
  into a small, ongoing delusion the speaker has to confess to.
* No stock material -- no dead-phone, no "the reminder didn't fire",
  no time-zone mix-up -- so the angle stays its own in a
  head-to-head comparison.

The program is deliberately tiny and deterministic: Python 3 standard
library only, no network, no randomness, no input.  It writes the line
to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, 141 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "I wished you happy birthday out loud in the shower, with "
    "genuine emotion, and my brain filed it under 'sent' — it even "
    "waited for your reply."
)

# Gate limits from RULES.txt: UTF-8 text of 1 to 200 characters.
MIN_CHARS = 1
MAX_CHARS = 200

# Cues the brief requires the line to carry: the birthday itself,
# the shower where the wish was delivered, and the misfiling.
REQUIRED_CUES = ("happy birthday", "shower", "filed it under 'sent'")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, a single
    sentence, and the birthday / shower / sent cues that make the
    excuse recognisably about this failure and no other.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only sentence-ending punctuation is the
    # final full stop, so the excuse cannot sprawl into a second beat.
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No doubled spaces or stray padding: the confession is sloppy
    # enough already without typographical help.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    # Guard the joke's spine on read-back: the excuse must escalate
    # past the misfiling into the brain waiting for a reply, which
    # is the confession that makes it more than a shower anecdote.
    assert "waited for your reply" in lowered, "punchline must stay"
    assert lowered.index("shower") < lowered.index("waited"), (
        "the shower delivery must precede the waiting"
    )


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
