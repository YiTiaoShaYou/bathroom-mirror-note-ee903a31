from pathlib import Path
NOTE = "You look well-rested today \u2014 mirrors don't lie, they just fog up."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(NOTE, encoding="utf-8")




