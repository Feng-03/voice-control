"""
main.py - TEST / DRY-RUN entry point.

Listens to the microphone and PRINTS what it hears and which command it would
trigger. It does NOT control the Mac yet (actions.py is not used).

Run from the project root:   python src/main.py
Stop with Ctrl+C or by saying "exit program".
"""

import config
from commands import match_command
from recognizer import VoiceRecognizer


def main():
    print("Loading model...")
    recognizer = VoiceRecognizer()

    mode = "grammar (commands only)" if config.USE_GRAMMAR else "free speech"
    print(f"Microphone : {recognizer.device_name} @ {recognizer.sample_rate} Hz")
    print(f"Mode       : {mode}")
    print("Listening... say a command (Ctrl+C to quit)\n")

    events = recognizer.listen()
    last_partial = ""

    try:
        for kind, text in events:
            if kind == "partial":
                # Live preview on one line; only redraw when it changes.
                if text != last_partial:
                    print(f"\r\033[2K  hearing: {text}", end="", flush=True)
                    last_partial = text
                continue

            # Final result: erase the live preview line first.
            print("\r\033[2K", end="")
            last_partial = ""

            if not text:
                continue  # silence or noise, nothing to show

            command = match_command(text)
            if command:
                print(f'Heard: "{text}"  ->  {command}')
            else:
                print(f'Heard: "{text}"  ->  (no matching command)')

            if command == "EXIT":
                print("Exit command heard. Bye!")
                break
    except KeyboardInterrupt:
        print("\nStopped with Ctrl+C.")
    finally:
        events.close()  # closes the microphone stream cleanly


if __name__ == "__main__":
    main()