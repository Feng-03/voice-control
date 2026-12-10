"""
commands.py - maps spoken phrases to command names.

Phrases must be lowercase and use WORDS for numbers ("tab one", not "tab 1"),
because Vosk outputs words, not digits.
"""

from typing import List, Optional

# Spoken phrase -> command name. Later, actions.py will turn each command
# name into a real keyboard shortcut.
COMMANDS = {
    "tab one": "TAB_1",
    "tab two": "TAB_2",
    "tab three": "TAB_3",
    "tab four": "TAB_4",
    "tab five": "TAB_5",
    "left screen": "SCREEN_LEFT",
    "right screen": "SCREEN_RIGHT",
    "new tab": "NEW_TAB",
    "incognito tab": "INCOGNITO_TAB",
    "exit program": "EXIT",  # two words so a stray "exit" can't quit by accident
}


def get_grammar() -> List[str]:
    """Phrases handed to Vosk. "[unk]" lets unrelated speech be rejected
    instead of being forced into the closest command."""
    return list(COMMANDS.keys()) + ["[unk]"]


def match_command(text: str) -> Optional[str]:
    """Return the command name for a recognized phrase, or None if no match."""
    return COMMANDS.get(text.strip().lower())