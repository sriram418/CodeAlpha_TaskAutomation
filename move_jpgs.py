import shutil
from pathlib import Path

SOURCE_DIR = Path("sample_downloads")
DEST_DIR = Path("jpg_archive")


def move_jpgs(src=SOURCE_DIR, dst=DEST_DIR):
    if not src.exists():
        print(f"Folder '{src}' not found. Create it or update SOURCE_DIR.")
        return

    dst.mkdir(parents=True, exist_ok=True)
    moved = 0

    for file in src.iterdir():
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg"}:
            target = dst / file.name

            if target.exists():
                count = 1
                while (dst / f"{file.stem}_{count}{file.suffix}").exists():
                    count += 1
                target = dst / f"{file.stem}_{count}{file.suffix}"

            shutil.move(str(file), str(target))
            print(f"Moved: {file.name} -> {target}")
            moved += 1

    print(f"\nDone! Moved {moved} image(s).")


if __name__ == "__main__":
    move_jpgs()
