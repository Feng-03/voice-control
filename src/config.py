"""
config.py - central settings for the voice-control project.
Edit values here instead of hunting through the other files.
"""

from pathlib import Path

# --- Paths -------------------------------------------------------------------
# Project root = the folder that contains src/ (one level above this file).
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Where the downloaded Vosk model lives.
MODEL_PATH = PROJECT_ROOT / "models" / "vosk-model-small-en-us-0.15"

# --- Audio -------------------------------------------------------------------
# Microphone to use. None = your Mac's default input device.
# Run `python -m sounddevice` to list devices, then put the device number
# (or name) here if the wrong mic gets picked.
AUDIO_DEVICE = None

# Sample rate in Hz. None = use the microphone's default rate
# (Vosk resamples internally, so any rate works).
SAMPLE_RATE = None

# How much audio to read per chunk, in seconds. Smaller = snappier updates.
BLOCK_SECONDS = 0.1

# --- Recognition -------------------------------------------------------------
# True  = only the phrases in commands.py can be recognized (accurate, fast).
# False = free speech: prints whatever Vosk hears (use this to debug).
USE_GRAMMAR = True

# Vosk log level: 0 = show info + warnings (e.g. words missing from the model's
# vocabulary), -1 = silent. Switch to -1 once everything works.
VOSK_LOG_LEVEL = 0