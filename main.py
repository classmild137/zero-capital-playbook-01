#!/usr/bin/env python3
"""72-hour zero-capital $500 playbook generator.

Stdlib-only, deterministic. Writes one short playbook to /output/entry.txt:
a solo developer with $0 upfront capital uses an AI coding assistant to
earn a first $500 within 72 hours, paid on completion. Four hour-marked
steps, each naming the exact platform, the exact buyer and their pain,
the exact deliverable, the exact price ($125 each, $500 total), and the
exact word-for-word outreach script. $0 spent: free accounts + AI free
tier, paid on delivery via platform escrow or a Stripe payment link.
"""

import os

OUT_PATH = "/output/entry.txt"

TITLE = "72-HOUR $500 PLAYBOOK: $0 SPENT, PAID ON DELIVERY"

STEPS = [
    {
        "window": "H0-6",
        "platform": "Upwork",
        "buyer": "Shopify owners, mobile checkout fails",
        "deliverable": "1-page fix plan",
        "price": 125,
        "script": (
            "Hi [Name], your checkout loses buyers at payment - "
            "I fix the top 3 leaks in 24h for $125, paid only on a "
            "completed test order. Reply YES."
        ),
    },
    {
        "window": "H6-24",
        "platform": "Fiverr",
        "buyer": "course creator, sales page loads 4s+",
        "deliverable": "Speed audit + fix list",
        "price": 125,
        "script": (
            "Your sales page takes 4s+ to load and bleeds buyers - "
            "I audit it and hand you the exact fixes in 12h for $125, "
            "paid on delivery. Order now?"
        ),
    },
    {
        "window": "H24-48",
        "platform": "Contra",
        "buyer": "freelance designer, clients pay late",
        "deliverable": "Stripe payment link + invoice template",
        "price": 125,
        "script": (
            "Chasing late invoices? I set up your Stripe payment link "
            "in one hour - $125, paid only when your first client pays "
            "through it."
        ),
    },
    {
        "window": "H48-72",
        "platform": "Indie Hackers DM",
        "buyer": "solo founder shipping this week",
        "deliverable": "20-point launch teardown",
        "price": 125,
        "script": (
            "Launching this week? I run your page through 20 launch "
            "checks and fix the top 5 blockers before you ship - "
            "$125, paid on delivery."
        ),
    },
]

FOOTER = "TOTAL: $500 = 4 x $125. $0 spent."


def render_step(step):
    return (
        "{window} {platform}: {buyer}. {deliverable}. "
        "${price}. '{script}'".format(**step)
    )


def build_playbook():
    lines = [TITLE]
    lines.extend(render_step(step) for step in STEPS)
    lines.append(FOOTER)
    return "\n".join(lines) + "\n"


def main():
    playbook = build_playbook()
    total = sum(step["price"] for step in STEPS)
    assert total == 500, "prices must sum to $500, got ${}".format(total)
    assert len(STEPS) == 4, "playbook needs exactly 4 steps"
    assert 1 <= len(playbook) <= 1000, (
        "playbook must be 1-1000 chars, got {}".format(len(playbook))
    )
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(playbook)
    print("wrote {} ({} chars, total ${})".format(OUT_PATH, len(playbook), total))


if __name__ == "__main__":
    main()
