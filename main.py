"""Write The First $1,000 Playbook entry text to /output/entry.txt."""

from pathlib import Path

ENTRY = """Sell a 10-episode Backlog Pack to business podcasters selling coaching/services, with thin show notes: $275 x 4 buyers = $1,100. One client sale covers their fee.
Day 1, start now ($0): agent lists 150 shows on Apple/YouTube (5k-50k audience, coaching/sponsor link, weak notes), finds contacts, makes free samples for the best 30 via captions/local Whisper: title, 150-word notes, 5 timestamps, 3 clip hooks.
Days 2-3: send 75/day with each show's sample. Offer: 10 episodes in 48h, $137.50 upfront by Stripe link, balance on delivery; follow up once.
Funnel, failures allowed: 150 -> 24 replies -> 8 calls -> 4 paid. Under 4 deposits by Day 4 noon, agent sends 75 more samples.
Days 4-6: agent drafts all 40 episodes from transcripts; you QC ~15 min each, deliver Day 5-6 batches.
Day 7: collect balances. $1,100 - ~$34 Stripe fees - $20 tools = ~$1,046 banked within 7 days."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
