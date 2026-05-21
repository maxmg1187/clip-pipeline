import os
import subprocess

BASE_OUTPUT = "/mnt/d/Game Clips/processed"

GAME_MAP = {
    'World-of-Warcraft': 'wow',
    'Counter-Strike-2': 'cs2',
    'League-of-Legends': 'league',
}

def parse_clip_info(filename):
    parts = filename.split('__')
    game_raw = parts[0]
    date = parts[1]
    game = GAME_MAP.get(game_raw, game_raw.lower())
    return game, date

def organize_clip(filename):
    game, date = parse_clip_info(filename)
    output_dir = os.path.join(BASE_OUTPUT, game, date)
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def compress_clip(input_path, output_path):
    print(f"Compressing: {input_path}")
    result = subprocess.run([
        'ffmpeg',
        '-i', input_path,
        '-vcodec', 'libx264',
        '-crf', '28',
        '-preset', 'medium',
        '-y',
        output_path
    ], capture_output=True, text=True)

    if result.returncode == 0:
        original_size = os.path.getsize(input_path)
        compressed_size = os.path.getsize(output_path)
        reduction = round((1 - compressed_size / original_size) * 100)
        print(f"Done! Reduced by {reduction}% ({original_size // 1024}KB → {compressed_size // 1024}KB)")
    else:
        print(f"ffmpeg error: {result.stderr}")

def process_clip(input_path):
    filename = os.path.basename(input_path)
    output_dir = organize_clip(filename)
    output_path = os.path.join(output_dir, filename)
    compress_clip(input_path, output_path)
    
    # remove original after successful compression
    if os.path.exists(output_path):
        os.remove(input_path)
        print(f"Removed original: {input_path}")
    else:
        print(f"Output not found, keeping original just in case")
    
    return output_path
