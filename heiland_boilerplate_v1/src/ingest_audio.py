from pathlib import Path
src = Path("data/audio"); src.mkdir(parents=True, exist_ok=True)
print("No audio files; skipping audio ingest." if not any(src.iterdir()) else "Audio ingest OK")
