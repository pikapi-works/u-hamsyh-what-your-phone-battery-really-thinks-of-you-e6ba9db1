"""What Your Phone Battery Really Thinks of You (25 words or fewer).

Craft notes: brief wants a deadpan witness at 3%, one specific detail
doing the work, no stacked complaints. The charge sheet is three
ordinary-week exhibits — a filmed sunset, two group-chat arguments —
and the closer is the detail only a battery would resent: being used
as a flashlight to find its own charger. That is the whole
relationship in one image. 23 words. Deterministic single line.
"""
import os

# Revision pass: cut a fourth exhibit (maps to a known address) to
# honour the brief's one-detail rule and the 25-word cap. Sunset,
# group chats, flashlight: leisure, conflict, and the final insult
# of lighting the search for its own charger. 23 words, deadpan.
ENTRY = (
    "Three percent left. You filmed a sunset, argued in two group "
    "chats, and used me as a flashlight to find my own charger."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
