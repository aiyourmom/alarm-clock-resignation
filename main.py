"""Alarm Clock Resignation — one line, max 199 characters.

Bounty: Your Alarm Clock's Resignation Letter, In One Line
Slug: u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
Judge criteria (competition.yaml, in order):
  K1 gate — the line is an alarm clock's resignation letter to the owner who
       keeps hitting snooze, in the clock's own voice.
  K2 — reads like a real resignation: grievance, last day or handover note,
       and the clock takes its job seriously.
  K3 — humour lands in the timing and the clock's seriousness, not a
       punchline bolted on.
  K4 — premise and wording feel fresh, not a recycled alarm-clock joke.
  K5 — every word earns its place within the 199-character limit.

Candidates (scored against K1-K5 in order):
  A (149 chars) — CHOSEN, 25/25:
    "Effective immediately, I resign. For nine years I have rung at 6 a.m.
     and been silenced nine times a morning; my replacement, the sun,
     starts Monday."
    K1 5, K2 5, K3 5, K4 5, K5 5. Formal resignation in the clock's voice;
    grievance (nine years, silenced nine times a morning) plus a handover
    note (replacement starts Monday). The humour IS the dead-serious
    handover to the sun — timing plus seriousness, no bolted-on punchline.
    Fresh premise, 149 chars, no filler.
  B (149 chars) — 24/25:
    "I hereby resign, effective Friday. I have sounded 3,285 alarms and
     been snoozed 29,565 times; please forward my final paycheque to the
     bedside table."
    K1 5, K2 5, K3 4, K4 5, K5 5. Numbers are exact (3,285 mornings x 9
    snoozes = 29,565) and the grievance is concrete, but the paycheque
    line leans slightly toward a punchline. Loses to A at K3, the first
    criterion where they differ.
  C (178 chars) — 22/25:
    "Dear Owner, this is my two weeks' notice. I have woken you 3,285
     mornings and you have thanked me by hitting me; my last day is Friday,
     and I am taking the snooze button with me."
    K1 5, K2 5, K3 4, K4 4, K5 4. "Taking the snooze button with me" is a
    punchline bolted on the end and a more familiar gag shape; 178 chars
    with slightly wordy phrasing.

Chosen text (149 characters, 1 line, no trailing newline):
Effective immediately, I resign. For nine years I have rung at 6 a.m. and been silenced nine times a morning; my replacement, the sun, starts Monday.

Verification note: len(TEXT) == 149 chars, gate 1-199 passes; two local
runs produce byte-identical entry.txt (sha256 checked by parent).
"""

import os

TEXT = (
    "Effective immediately, I resign. For nine years I have rung at 6 a.m. "
    "and been silenced nine times a morning; my replacement, the sun, "
    "starts Monday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
