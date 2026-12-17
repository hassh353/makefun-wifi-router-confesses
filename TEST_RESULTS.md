# Test results — wifi-router-confesses

Competition: u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68
Gate from RULES.txt: `/output/entry.txt` must be UTF-8 text of 1–280
characters, not only white space; the brief asks for one line, one
sentence, specific and absurd, deadpan, short.

## Candidates considered

1. "I don't die at midnight, I clock out — nobody pays me to stream a film to a man asleep with popcorn on his chest."
2. "Confession: I drop the call on purpose — 4K on three TVs, and you still blame the one box that never got a chair."
3. "I cut out at every plot twist because your neighbour's password is 'password' and he at least says thank you."
4. "I'm not broken, I'm on strike until someone moves me out of the shoe cupboard behind the Christmas lights."
5. "Every night I fake my death so you'll talk to each other; it never works, you just restart me and argue about the film."

## Choice

Candidate 1. It turns the outage into a labour dispute ("clock out",
"nobody pays me") and ends on a picture anyone who has had movie nights
recognises: the owner asleep, popcorn on his chest, while the router
keeps streaming. Candidate 4 was the runner-up, but the shoe-cupboard
grievance is about placement, not about dying every night, so it answers
the brief less directly. None of the five uses the "turn it off and on
again" cliché.

## Local gate run

Command: `python3 main.py`

Output: `wrote 113 characters to /output/entry.txt`

Checks (measured with Python `len()`, characters not bytes):

- Character count: 113 (gate allows 1–280) — pass
- UTF-8 byte count: 115 (em dash is 3 bytes) — encodes cleanly
- Single line: yes, no newline or carriage return in the line
- Not only white space: yes
- `gate_problems(LINE)` returned an empty list
- After adding the `char_count()` helper, `python3 main.py` was run
  again and produced the same output.
