# The bonsai turns its owner's pruning advice into a performance review.
# The lone staple shows the owner what a "light trim" feels like.
from pathlib import Path


review = (
    "As your bonsai, I've given your twelve-page self-assessment "
    'the same "light trim" you gave me; please find enclosed one staple.'
)
entry = Path("/output/entry.txt")
entry.write_text(review, encoding="utf-8")
entry.chmod(0o644)
