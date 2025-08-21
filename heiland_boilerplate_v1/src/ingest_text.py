from pathlib import Path
p = Path("data/text"); p.mkdir(parents=True, exist_ok=True)
(p/"test.txt").write_text("Test-Notiz. Drei Sätze. Ende.\n")
print("OK text → test.txt")
