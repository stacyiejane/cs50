from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)

note_file = folder / "french_note.txt"
note_file.write_text("avenir = future\n")

print("Saved at:", note_file)
print("Content:", note_file.read_text().strip())