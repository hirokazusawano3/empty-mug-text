import os

ENTRY = "You carried me through 3 meetings, 2 water-cooler refills and 1 fire drill, and at 3 PM I am still empty — I am a mug, not a step counter."


# Construction notes (empty-mug-text):
# - Candidates drafted (5): the 'essential equipment' payroll gag; the
#   'coffee?' texts to Dana, where the mug is the only one in the thread
#   who can fix it; the coffee ring held like a wedding band; the
#   refill-order line (water cooler, printer paper, patience with
#   Kevin); and the step-counter cascade. Pairwise against the brief
#   (funniest, most in-voice, most on-subject) the cascade won: the
#   specifics are the mug's actual day in a 3-2-1 multiplication, and
#   the last beat reframes the mug as a fitness tracker. The Dana
#   line's 'thread' hinge is thinner, and the wedding-band line ends
#   on an image instead of a punch.
# - Hinge: "carried" — being carried all day flips into the
#   step-counter verdict; the funniest word ("counter") is last and
#   the conclusion is left unstated. Format re-audit: one line, one
#   sentence, 138/160 chars (machine-counted), mug texting voice
#   throughout.
MAX_CHARS = 160


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    enders = sum(text.count(mark) for mark in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be exactly one sentence"
    digits = [int(ch) for ch in text if ch.isdigit()]
    assert digits[:3] == [3, 2, 1], "the 3-2-1 cascade must stay in order"
    assert text.endswith("step counter."), "the hinge verdict must stay last"
    assert "fire drill" in text, "the fire drill errand must be present"
    assert text.count("I am") == 2, "the mug must introduce itself twice"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
