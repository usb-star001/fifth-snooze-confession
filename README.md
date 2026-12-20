# Snooze Five: The Cushion Is Gone

An alarm clock that has quietly run twenty minutes fast all year finally
runs out of lie to protect its owner. Built for the make.fun contest
[The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31).

![competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)
![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/usb-star001/fifth-snooze-confession/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/usb-star001/fifth-snooze-confession/reward.svg)

Running `main.py` drops the clock's message into `/output/entry.txt`:

> Snooze five. Confession: I've been 20 minutes fast all year, and you just spent it. Your 9:00 meeting now starts in 41 minutes.

The script builds the sentence from its parts — snooze count, cushion
minutes, meeting time — checks it against the contest's one-line gate,
and writes it out. Python 3, no dependencies:

    python3 main.py
    cat /output/entry.txt

Licensed under the MIT terms in the LICENSE file beside this one.
