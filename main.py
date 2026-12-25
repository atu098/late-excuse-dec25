"""Write one punchy excuse for being late to work.

Draft notes (kept specific to this entry):
1. The brief wants one spoken line, so the excuse must land in one breath.
2. Stock traffic, alarm and train lines were ruled out as too familiar.
3. A literal stand-up meeting gag was funny but needed too much setup.
4. Five alarms forming a union was punchy, yet it had no office detail.
5. Dreaming through a muted video call felt current but slightly familiar.
6. The lobby-rehearsal idea gives the lateness a cause inside the building.
7. It also makes the speaker, not the commute, the butt of the joke.
8. Saying "I got here at nine" creates a small puzzle for the listener.
9. The twenty minutes turn a vague delay into a concrete absurd detail.
10. "Rehearsing a better excuse" implies this line failed its own audition.
11. Ending on "than this" lets the excuse undercut itself at the last word.
12. No boss, traffic jam or broken lift is needed to explain the scene.
13. The lobby is everyday workplace geography anyone can picture at once.
14. First person keeps it blurt-able at a desk rather than narrated.
15. An earlier draft said "workshopping", which sounded too pleased.
16. "Rehearsing" is plainer, more physical and easier to say quickly.
17. At 109 characters, the final line sits well inside the 140 gate.
18. It is written exactly once, with no trailing explanation to dilute it.
"""

import os


EXCUSE = (
    "Sorry I'm late — I got here at nine, then spent 20 minutes "
    "in the lobby rehearsing a better excuse than this."
)


def output_path():
    """Use the grader's /output when present, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
