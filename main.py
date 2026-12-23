from pathlib import Path


review = (
    "As your basil, I give you full marks for organization and none for watering; "
    "the rest of the team is alphabetized above the stove."
)
entry = Path("/output/entry.txt")
entry.write_text(review, encoding="utf-8")
entry.chmod(0o644)
