import time
import os
import sys
sys.stdout.reconfigure(line_buffering=True)
from processor import process_clip

WATCH_PATH = "/mnt/d/Game Clips"
POLL_INTERVAL = 5

def get_clips(path):
    try:
        return {
            f for f in os.listdir(path)
            if f.endswith('.mp4') and os.path.isfile(os.path.join(path, f))
        }
    except Exception as e:
        print(f"Error reading folder: {e}")
        return set()

def wait_for_file(path):
    previous_size = -1
    while True:
        current_size = os.path.getsize(path)
        if current_size == previous_size:
            print(f"File stable at {current_size} bytes")
            break
        previous_size = current_size
        time.sleep(2)

if __name__ == "__main__":
    print(f"Watching {WATCH_PATH} for new clips...")
    known_clips = get_clips(WATCH_PATH)
    print(f"Found {len(known_clips)} existing clips, ignoring those")

    while True:
        time.sleep(POLL_INTERVAL)
        current_clips = get_clips(WATCH_PATH)
        new_clips = current_clips - known_clips

        for clip in new_clips:
            full_path = os.path.join(WATCH_PATH, clip)
            print(f"New clip detected: {full_path}")
            wait_for_file(full_path)
            output_path = process_clip(full_path)
            print(f"Pipeline complete! Clip saved to: {output_path}")

        known_clips = current_clips
