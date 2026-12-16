"""One-line excuse for hitting snooze one more time.

Candidate pool (19), judged pairwise on specificity, surprise, and how
human the excuse sounds -- in that order, with originality as tiebreak:

 1. I wasn't snoozing, I was giving my dreams a chance to file an appeal.
 2. My alarm said seven, but my body filed for a nine-minute extension.
 3. Getting up now would make yesterday's 1 a.m. decisions look intentional.
 4. The bed made a counteroffer: nine more minutes, no questions asked.
 5. I had to check whether the dream where I was rich had a sequel.
 6. My cat was asleep on my feet, and I am not a monster.
 7. I was waiting for my motivation to finish loading; it is at four percent.
 8. The snooze button is the only deadline I have ever met early.
 9. That alarm was set by last-night me, a much more optimistic person.
10. Technically I woke up; I just outsourced staying awake to future me.
11. My pillow whispered "one more," and honestly, it has seniority.
12. I can't get up mid-dream; I was winning an argument with my landlord.
13. Nine minutes is my commute from denial to responsibility.
14. I snoozed to let the coffee I haven't made yet catch up emotionally.
15. The alarm went off, but my soul was still in airplane mode.
16. I was researching whether mornings improve if you ignore them.
17. Obeying the first alarm feels like taking orders from a machine.
18. My blanket has custody until 7:09; I'm respecting the agreement.
19. I needed nine minutes to forgive last-night me for this alarm.

Pairwise tournament:
- R1: 1>16 (appeal is more specific than generic research),
  3>7 (1 a.m. decisions beat a loading-bar cliche),
  4>11 (counteroffer has a cleaner bargain than seniority),
  5>12 (rich-dream sequel is warmer than landlord argument),
  6>14 (cat on feet is instantly human; coffee line is strained),
  8>13 (deadline-met-early is sharper than denial commute),
  9>19 (same last-night-me root; 9 names the optimist directly),
  10>15 (outsourcing to future me beats airplane-mode stock phrase),
  18>2 (blanket custody is more surprising than filing an extension),
  17 gets the bye as the principles angle.
- QF: 3>1 (concrete 1 a.m. shame out-specifics dream appeal),
  6>4 (a real cat beats a talking bed for human),
  9>8 (split-self optimist is more original than deadline gag),
  18>10 (custody agreement is a fresher image than future-me),
  17 falls to 3 on specificity in the play-in.
- SF: 6 vs 3 -> 3 (cat is sweet but a known excuse; 1 a.m. decisions
  incriminate the speaker, which is funnier), 9 vs 18 -> 9 (blanket
  custody is cute, but last-night me is the excuse everyone has lived).
- Final: 9 vs 3 -> 9. Both blame a past self, but 9 turns that self
  into a separate, deluded character the speaker can refuse, which
  lands as an actual excuse rather than a confession.

Revision log:
- v1: "That alarm was set by last-night me, a much more optimistic
  person." Flat ending; no refusal, so it read as an observation.
- v2: added the speaker pushing back against that past self, giving
  the line a punchline and making it usable as an excuse.
- v3: tightened wording and sharpened the characterisation of
  last-night me so the final word carries the joke.
"""

LINE = (
    "I hit snooze because last-night me set that alarm, "
    "and I don't take orders from that delusional optimist."
)


def main() -> None:
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert len(LINE) <= 120, f"line is {len(LINE)} chars, over the 120 limit"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
