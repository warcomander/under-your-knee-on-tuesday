# Under Your Knee, On Tuesday

[![make.fun · u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/warcomander/under-your-knee-on-tuesday/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/warcomander/under-your-knee-on-tuesday/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

One line from a suitcase after the trip, in exactly 100 characters.
The owner told the airline the zipper broke in transit. The suitcase
corrects the record: it broke under the owner's knee, in the hotel,
on Tuesday — sat on to force it shut, then blamed on baggage handling.

Why this line: a specific grievance only a suitcase could testify to,
told deadpan with evidence instead of adjectives. The false claim
comes first, then place, day, and body part land the accusation, and
nothing follows the punchline.

Running it writes entry.txt into /output, or into OUTPUT_DIR when
that variable points somewhere else:

    python3 main.py
    OUTPUT_DIR=/tmp/out python3 main.py

Before writing, the program checks the gate itself: UTF-8, one
clean line, between 1 and 160 characters, no padding, no wrapping
quotes, no control characters. After writing, it reads the file
back and refuses to finish unless the bytes match the line and
the count is exactly 100.

MIT licensed; the LICENSE file carries the terms.
