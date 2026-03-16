"""scripts/reset_db.py — Clear all data (dev use only)"""
import sys, shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config.settings import settings

def reset():
    print("⚠️  This will delete ALL uploaded documents and the vector index.")
    confirm = input("Type 'yes' to confirm: ").strip()
    if confirm != "yes":
        print("Aborted.")
        return

    for folder in [settings.UPLOAD_FOLDER, settings.CHROMA_DB_PATH, settings.PROCESSED_FOLDER]:
        if folder.exists():
            shutil.rmtree(folder)
            folder.mkdir(parents=True)
            print(f"  Cleared: {folder}")

    print("✅ Reset complete.")

if __name__ == "__main__":
    reset()
