"""First $1,000 Playbook entry.

Writes one short plan (895 characters) to /output/entry.txt: how a newcomer
makes $1,000 in seven days with an AI agent by selling booked jobs to trades
firms whose quote requests went unanswered.
"""

TEXT = """$1,000 in 7 days: sell booked jobs, not software.

Plumbers, HVAC and electricians lose jobs to unanswered quote requests. Your agent chases them and books the work: $99 per booked job, nothing upfront - cheap against a $300+ ticket.

Day 1: Agent lists 60 firms whose reviews say "no response", pitches a free 48h pilot: "send 30 stale requests; pay only for bookings."
Days 2-3: Agent emails/DMs all 60, books calls. Expect 6 pilots.
Days 3-5: Agent texts pilot lists (~40 names each), answers replies, books jobs, sends a $99 card link per booking, paid same day.
Days 5-7: Agent pitches 60 more firms, pilot bookings as proof.

Math (failures in): 6 pilots x 40 chases = 240; 15% reply (36); 40% book = 14 x $99 = $1,386. Less card fees (~$44) and credits ($30): $1,312 net; 11 jobs still nets $1,024. Start cost $30. Flops priced in.

Start today: build the list, send 20 pitches by dinner."""


import os


def write_entry():
    # Gate guard: the sealed scorer accepts 1-900 characters of UTF-8 text.
    assert 1 <= len(TEXT) <= 900, len(TEXT)
    assert TEXT.strip(), "entry text must not be only whitespace"
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_err = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(TEXT)
            return path
        except OSError as err:  # fall through to the local path in dev runs
            last_err = err
    raise last_err


if __name__ == "__main__":
    write_entry()
