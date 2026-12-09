"""72-Hour Zero-Capital $500 Playbook entry.

Writes one playbook text (1-1000 UTF-8 chars) to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

PLAYBOOK = (
    "72-HOUR $500 PLAYBOOK - $0 START\n"
    "SELL: a one-page website for local businesses with no website.\n"
    "HOURS 0-2 FIND BUYERS: Google Maps, search 'plumber near me' and "
    "'hair salon near me' in your city. List 40 businesses with no website "
    "or Facebook-only. Their pain: Google searchers find nothing and book "
    "a rival.\n"
    "HOURS 2-4 OUTREACH: WhatsApp or Instagram DM all 40, copy this exactly: "
    "'Hi [Name], I'm [Your Name], a local web developer. I found [Business] "
    "on Google Maps - you have no website, so people searching \"[service] "
    "near me\" can't find you. I build a one-page site (services, prices, "
    "photos, WhatsApp button, Maps pin) in 24 hours for $50, paid only when "
    "it's live. Reply YES and I'll send a preview tonight.'\n"
    "HOURS 4-72 BUILD AND CLOSE: build each YES in 2 hours with your AI "
    "coding assistant (one HTML file, free Netlify hosting). Send preview, "
    "collect $50 by bank transfer or PayPal on approval, then publish. "
    "10 YES from 40 messages = 10 x $50 = $500 in 72 hours, $0 spent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
