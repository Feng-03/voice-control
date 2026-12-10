"""
recognizer.py - listens to the microphone and turns speech into text with Vosk.
Everything runs locally: no audio or text leaves this computer.
"""

import json
import queue
import sys

import sounddevice as sd
from vosk import KaldiRecognizer, Model, SetLogLevel

import config
from commands import get_grammar


class VoiceRecognizer:
    """Wraps the Vosk model and the microphone stream."""

    def __init__(self):
        SetLogLevel(config.VOSK_LOG_LEVEL)

        # Fail early with a clear message if the model folder is missing.
        if not config.MODEL_PATH.exists():
            raise FileNotFoundError(f"Vosk model not found at: {config.MODEL_PATH}")

        # Find the microphone and the sample rate to use.
        device_info = sd.query_devices(config.AUDIO_DEVICE, "input")
        self.device_name = device_info["name"]
        self.sample_rate = int(config.SAMPLE_RATE or device_info["default_samplerate"])

        # Load the model (takes a second or two).
        self._model = Model(str(config.MODEL_PATH))

        # Restricted grammar (only our commands) or free speech.
        if config.USE_GRAMMAR:
            self._rec = KaldiRecognizer(
                self._model, self.sample_rate, json.dumps(get_grammar())
            )
        else:
            self._rec = KaldiRecognizer(self._model, self.sample_rate)

        # Audio chunks from the mic callback wait here for the main loop.
        self._audio_queue = queue.Queue()

    def _on_audio(self, indata, frames, time_info, status):
        """Called by sounddevice on a background thread for every audio chunk."""
        if status:
            print(f"[audio warning] {status}", file=sys.stderr)
        self._audio_queue.put(bytes(indata))

    def listen(self):
        """Open the mic and yield ("partial" | "final", text) forever.

        "partial" = live guess while you are still speaking.
        "final"   = the finished phrase, sent after a short pause.
        """
        blocksize = int(self.sample_rate * config.BLOCK_SECONDS)
        with sd.RawInputStream(
            samplerate=self.sample_rate,
            blocksize=blocksize,
            device=config.AUDIO_DEVICE,
            dtype="int16",
            channels=1,
            callback=self._on_audio,
        ):
            while True:
                data = self._audio_queue.get()
                if self._rec.AcceptWaveform(data):
                    text = json.loads(self._rec.Result()).get("text", "")
                    yield "final", text
                else:
                    text = json.loads(self._rec.PartialResult()).get("partial", "")
                    yield "partial", text