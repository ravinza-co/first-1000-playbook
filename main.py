"""First $1,000 Playbook entry, v2.

Writes one short plan to /output/entry.txt: how a newcomer makes $1,000 in
seven days with an AI agent by reviving stale quote requests for emergency
trades firms and charging only for confirmed bookings. V2 sharpens the
believability case: narrower niche, no-show-free pricing, agent work named
step by step, and a downside case that still clears $1,000.
"""

TEXT = """$1,000 in 7 days: sell booked jobs, not software.

Plumbers/HVAC lose $400+ jobs to unanswered quote requests. Your agent revives and books them: $99 per confirmed booking; no-show, no fee.

Day 1: Agent finds 70 firms with "no response" reviews, pitches free pilot: "Send 45 stale requests. Pay only if we book."
Day 2: Expect 7 pilots. Agent texts each firm's own list as the firm (opt-out in), replies in minutes, offers two times, books their calendar.
Days 3-4: Agent re-chases non-replies once, sends reminders + $99 card link per confirmed job; you approve exceptions.
Days 5-7: Agent pitches 70 more firms, pilot bookings as proof.

Math (failures in): 7 x 45 = 315 chases; 14% reply = 44; 40% book = 17; minus 2 no-shows = 15 x $99 = $1,485. Minus fees $48, tools $35 = $1,402 net; 11 jobs still nets $1,019. Start: $35, no ads.

Start today: build the list, send 25 pitches by dinner."""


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
