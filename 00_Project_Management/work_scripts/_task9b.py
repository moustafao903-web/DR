import os, sys, shutil, hashlib
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")
lines = []

def out(text=""):
    lines.append(str(text))
    print(text)

def out_rule(char="="):
    out(char * 70)

def move_with_dup(src, dst_dir):
    dst_dir.mkdir(parents=True, exist_ok=True)
    if src.is_file():
        stem = src.stem
        suffix = src.suffix
        dst = dst_dir / src.name
        if dst.exists():
            counter = 1
            while dst.exists():
                dst = dst_dir / f"{stem}_dup{counter}{suffix}"
                counter += 1
            out(f"  DUPLICATE, renamed to: {repr(dst.name)}")
    else:
        dst = dst_dir / src.name
        if dst.exists():
            counter = 1
            while dst.exists():
                dst = dst_dir / f"{src.name}_dup{counter}"
                counter += 1
            out(f"  DUPLICATE, renamed to: {repr(dst.name)}")
    try:
        shutil.move(str(src), str(dst))
        return True, str(dst), None
    except Exception as e:
        return False, None, str(e)# ================================================================
# PART B: ARCHIVE 99_Old_Archive_TEMP
# ================================================================
out_rule()
out(" PART B: ARCHIVE 99_Old_Archive_TEMP\)
