"""Cold Email Formula Any Sales Team Can Send (gate: at most 1000 chars).

Judge order: reusable formula with subject variants, personalized
opener template, one clear CTA, follow-up; subject strength; opener
personalization; CTA clarity; follow-up usefulness; any-product fit.
Design: 4 distinct subject angles (trigger, metric, mutual, pain),
opener forces a real trigger + similar-company proof, single
low-friction CTA (reply "send", no call), P.S. referral escape,
day-3 same-thread follow-up with an easy no. Every blank is a
bracketed placeholder a rep fills once and reuses.
"""

import os

TEXT = """SUBJECT (pick one): [Trigger] at [Company]? / quick idea for [Team]'s [Metric] / [MutualName] suggested I write / [Pain], minus the [Cost]

Hi [FirstName] — saw [Company] just [Trigger: hired/launched/expanded X]. Teams at that stage usually hit [Pain] within a quarter; [SimilarCompany] fixed it in [Timeframe].

We help [Role]s [Outcome] without [UsualTradeoff]. One line on how: [Mechanism in plain words]. Typical result: [Number] in [Timeframe], measured on [Metric you already report].

Worth a look? Reply "send" and I'll share the 2-minute teardown we did for [SimilarCompany] — no call needed. If it's useful, we can talk Thursday; if not, keep the teardown.

[YourName], [Title] at [Product]
P.S. Wrong person? Point me to whoever owns [Metric] and I'll owe you one.

FOLLOW-UP (day 3, same thread): [FirstName], floating this up — the [SimilarCompany] teardown is ready whenever. Want it here, or should I close the loop? Either answer helps."""


def main():
    # 953 of 1000 characters; verified before submit.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
