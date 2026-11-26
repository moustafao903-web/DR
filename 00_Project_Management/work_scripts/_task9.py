import os, sys, shutil, hashlib
from pathlib import Path
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")
lines = []

def out(text=""):
    lines.append(str(text))
    print(text)

def out_rule(char="="):
    out(char * 70)

def move_with_dup(src, dst_dir):
    """Move src to dst_dir. If dst exists, append _dup{counter} before extension (files) or after name (dirs)."""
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
        return False, None, str(e)

def sha256_file(path):
    h = hashlib.sha256()
    try:
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(65536), b''):
                h.update(chunk)
    except Exception as e:
        return f"ERROR: {e}"
    return h.hexdigest()

def dir_stats(path):
    """Return (recursive_file_count, total_size_bytes)"""
    file_count = 0
    total_size = 0
    try:
        for item in path.rglob("*"):
            if item.is_file():
                file_count += 1
                try:
                    total_size += item.stat().st_size
                except Exception:
                    pass
    except Exception:
        pass
    return file_count, total_size

# ================================================================
# PART A: EXTRACT ONE shamela.bin TO 03_Sources_and_References
# ================================================================
out_rule()
out("PART A: EXTRACT ONE shamela.bin TO 03_Sources_and_References")
out_rule()

shamela_dst_dir = ROOT / "03_Sources_and_References" / "shamela_data"
try:
    shamela_dst_dir.mkdir(parents=True, exist_ok=True)
    out(f"  OK: created/verified {repr(str(shamela_dst_dir))}")
except Exception as e:
    out(f"  ERROR creating {repr(str(shamela_dst_dir))}: {e}")

shamela_candidates = [
    ROOT / "99_Old_Archive_TEMP" / "shamela.bin",
    ROOT / "99_Old_Archive_TEMP" / "01_SOURCE_ORIGINAL" / "shamela.bin",
    ROOT / "99_Old_Archive_TEMP" / "data" / "shamela.bin",
    ROOT / "99_Old_Archive_TEMP" / "00_BACKUP_ORIGINAL_FULL" / "data" / "shamela.bin",
]

found_shamela = None
for c in shamela_candidates:
    out(f"  Checking: {repr(str(c))} -> exists={c.exists()}")
    if c.exists() and c.is_file():
        found_shamela = c
        out(f"  FOUND first copy at: {repr(str(c))}")
        break

if found_shamela is None:
    out("  ERROR: No shamela.bin found at any candidate path")
else:
    # Copy2 the first found
    dst_path = shamela_dst_dir / "shamela.bin"
    try:
        shutil.copy2(str(found_shamela), str(dst_path))
        out(f"  COPIED: {repr(str(found_shamela))} -> {repr(str(dst_path))}")
    except Exception as e:
        out(f"  ERROR copying: {e}")
        dst_path = None

    if dst_path and dst_path.exists():
        copy_size = dst_path.stat().st_size
        copy_sha = sha256_file(dst_path)
        out(f"  Copy size: {copy_size} bytes ({copy_size / (1024*1024):.4f} MB)")
        out(f"  Copy SHA-256: {copy_sha}")

        # Verify all 4 copies identical
        out(f"\n  Verifying all 4 source copies:")
        all_shas = []
        for c in shamela_candidates:
            if c.exists() and c.is_file():
                sz = c.stat().st_size
                sha = sha256_file(c)
                all_shas.append(sha)
                out(f"    {repr(str(c))}: size={sz} bytes, sha256={sha}")
            else:
                out(f"    {repr(str(c))}: NOT FOUND")
                all_shas.append(None)

        non_none_shas = [s for s in all_shas if s is not None]
        identical = len(set(non_none_shas)) == 1 and len(non_none_shas) > 0
        out(f"\n  All copies identical: {'yes' if identical else 'no'}")